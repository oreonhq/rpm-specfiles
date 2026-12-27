# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 03210c169b2e5f122fd7e12070c7423f4fbf9139cecdeb9c6a11ef4d46773574

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
Name:           glib2
Version:        2.90.3
Release:        1%{?dist}
Summary:        A library of handy utility functions

License:        LGPL-2.1-or-later
URL:            https://www.gtk.org
Source0:        https://download.gnome.org/sources/glib/2.90/glib-%{version}.tar.xz

# https://gitlab.gnome.org/GNOME/glib/-/merge_requests/903
Patch:        gnutls-hmac.patch

Patch:        default-terminal.patch
Patch:        glib-string-sign-conversion.patch

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  perl-interpreter
BuildRequires:  glibc-devel
BuildRequires:  libattr-devel
BuildRequires:  libselinux-devel
BuildRequires:  meson
BuildRequires:  systemtap-sdt-devel
BuildRequires:  systemtap-sdt-dtrace
%if %{without bootstrap}
BuildRequires:  pkgconfig(gi-docgen)
%endif
BuildRequires:  pkgconfig(libelf)
BuildRequires:  pkgconfig(libffi)
BuildRequires:  pkgconfig(libpcre2-8)
BuildRequires:  pkgconfig(mount)
%bcond_with sysprof
%if %{with sysprof}
BuildRequires:  pkgconfig(sysprof-capture-4)
%endif
BuildRequires:  pkgconfig(zlib)
BuildRequires:  python3-devel
%if %{without bootstrap}
BuildRequires:  /usr/bin/g-ir-scanner
%endif
BuildRequires:  /usr/bin/rst2man

# Dependencies for tests
BuildRequires:  shared-mime-info
BuildRequires:  /usr/bin/dbus-daemon
BuildRequires:  /usr/bin/update-desktop-database

# For gnutls-hmac.patch. We now dlopen libgnutls.so.30 so that we can build a
# static glib2 without depending on a static build of GnuTLS as well. This will
# ensure we notice if the GnuTLS soname bumps, so that we can update our patch.
BuildRequires:  gnutls
BuildRequires:  oreon-rpm-macros >= 1-14
%if 0%{?__isa_bits} == 64
Requires: libgnutls.so.30()(64bit)
%else
Requires: libgnutls.so.30
%endif

Provides: bundled(cmph)
Provides: bundled(dirent)
Provides: bundled(gnulib)
Provides: bundled(gvdb)
Provides: bundled(libcharset)
Provides: bundled(xdgmime)

# glib typelib files moved from gobject-introspection to glib2 in F40
Conflicts: gobject-introspection < 1.79.1

%description
GLib is the low-level core library that forms the basis for projects
such as GTK+ and GNOME. It provides data structure handling for C,
portability wrappers, and interfaces for such runtime functionality
as an event loop, threads, dynamic loading, and an object system.

%package devel
Summary: A library of handy utility functions
Requires: %{name}%{?_isa} = %{version}-%{release}
# Required by gdbus-codegen
Requires: python3-packaging
# glib gir files moved from gobject-introspection-devel to glib2-devel in F40
Conflicts: gobject-introspection-devel < 1.79.1

%description devel
The glib2-devel package includes the header files for the GLib library.

%if %{without bootstrap}
%package doc
Summary: A library of handy utility functions
Requires: %{name}%{?_isa} = %{version}-%{release}

%description doc
The glib2-doc package includes documentation for the GLib library.
%endif

%package static
Summary: glib static
Requires: %{name}-devel = %{version}-%{release}
Requires: pcre2-static
%if %{with sysprof}
Requires: sysprof-capture-static
%endif

%description static
The %{name}-static subpackage contains static libraries for %{name}.

%package tests
Summary: Tests for the glib2 package
Requires: %{name}%{?_isa} = %{version}-%{release}

%description tests
The glib2-tests package contains tests that can be used to verify
the functionality of the installed glib2 package.

%prep
%oreon_sha256

%autosetup -n glib-%{version} -p1

%build
%meson \
    -Dglib_debug=disabled \
    -Dinstalled_tests=true \
    -Dgnutls=true \
    --default-library=both \
%if %{without bootstrap}
    -Ddocumentation=true \
    -Dintrospection=enabled \
%else
    -Ddocumentation=false \
    -Dintrospection=disabled \
%endif
%if %{with sysprof}
    -Dsysprof=enabled \
%else
    -Dsysprof=disabled \
%endif
    %{nil}
%meson_build

%install
%meson_install

# Perform byte compilation manually on paths outside the usual locations
%py_byte_compile %{python3} %{buildroot}%{_datadir}

mv %{buildroot}%{_bindir}/gio-querymodules %{buildroot}%{_bindir}/gio-querymodules-%{__isa_bits}
sed -i -e "/^gio_querymodules=/s/gio-querymodules/gio-querymodules-%{__isa_bits}/" %{buildroot}%{_libdir}/pkgconfig/gio-2.0.pc

mkdir -p %{buildroot}%{_libdir}/gio/modules
touch %{buildroot}%{_libdir}/gio/modules/giomodule.cache


%oreon_autosplit \
  skip:%{_libdir}/gio/modules/giomodule.cache \
  "attr(0755,root,root):%{_bindir}/gtester-report" \
  tests:%{_libexecdir}/installed-tests \
  tests:%{_datadir}/installed-tests \
  static:%{_libdir}/*.a \
  opt:doc:%{_datadir}/doc/gio-2.0 \
  opt:doc:%{_datadir}/doc/gio-unix-2.0 \
  opt:doc:%{_datadir}/doc/girepository-2.0 \
  opt:doc:%{_datadir}/doc/glib-2.0 \
  opt:doc:%{_datadir}/doc/glib-unix-2.0 \
  opt:doc:%{_datadir}/doc/gmodule-2.0 \
  opt:doc:%{_datadir}/doc/gobject-2.0 \
  main:%{_bindir}/gio \
  main:%{_bindir}/gio-querymodules* \
  main:%{_bindir}/glib-compile-schemas \
  main:%{_bindir}/gsettings \
  main:%{_bindir}/gdbus \
  main:%{_bindir}/gapplication \
  main:%{_mandir}/man1/gio.1* \
  main:%{_mandir}/man1/gio-querymodules.1* \
  main:%{_mandir}/man1/glib-compile-schemas.1* \
  main:%{_mandir}/man1/gsettings.1* \
  main:%{_mandir}/man1/gdbus.1* \
  main:%{_mandir}/man1/gapplication.1* \
  devel:%{_libdir}/glib-2.0 \
  devel:%{_datadir}/glib-2.0/dtds \
  devel:%{_datadir}/glib-2.0/gdb \
  devel:%{_datadir}/glib-2.0/gettext \
  devel:%{_datadir}/glib-2.0/schemas/gschema.dtd \
  devel:%{_datadir}/glib-2.0/valgrind \
  devel:%{_datadir}/glib-2.0/codegen \
  devel:%{bash_completions_dir}/gresource \
  devel:%{_bindir} \
  devel:%{_mandir}/man1 \
  devel:%{_datadir}/gdb \
  devel:%{_datadir}/gettext \
  devel:%{_datadir}/systemtap

%transfiletriggerin -- %{_libdir}/gio/modules
gio-querymodules-%{__isa_bits} %{_libdir}/gio/modules &> /dev/null || :

%transfiletriggerpostun -- %{_libdir}/gio/modules
gio-querymodules-%{__isa_bits} %{_libdir}/gio/modules &> /dev/null || :

%transfiletriggerin -- %{_datadir}/glib-2.0/schemas
glib-compile-schemas %{_datadir}/glib-2.0/schemas &> /dev/null || :

%transfiletriggerpostun -- %{_datadir}/glib-2.0/schemas
glib-compile-schemas %{_datadir}/glib-2.0/schemas &> /dev/null || :

%check
# give more leeway on test timeouts to slower builders e.g. on current riscv64
%meson_test --timeout-multiplier 3

%oreon_files
%license LICENSES/LGPL-2.1-or-later.txt
%doc NEWS README.md
%dir %{_datadir}/glib-2.0
%dir %{_datadir}/glib-2.0/schemas
%dir %{_libdir}/gio
%dir %{_libdir}/gio/modules
%ghost %{_libdir}/gio/modules/giomodule.cache

%oreon_files devel

%if %{without bootstrap}
%oreon_files doc
%endif

%oreon_files static

%oreon_files tests


%changelog
%autochangelog
