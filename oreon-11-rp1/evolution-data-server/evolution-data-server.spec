# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7872fc206b682e8fd8899bb251ad8790704f7b84f3bade48700051333573253d
%global debug_package %{nil}

Name: evolution-data-server
Version: 3.62.2
Release: 1%{?dist}
Summary: Backend data server for Evolution
License: LGPL-2.0-or-later
URL: https://gitlab.gnome.org/GNOME/evolution/-/wikis/home
Source0: https://download.gnome.org/sources/evolution-data-server/3.62/evolution-data-server-%{version}.tar.xz

Requires: %{name}-langpacks = %{version}-%{release}
Requires: libical-glib >= 4.0.7
Recommends: pinentry

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: gettext
BuildRequires: gperf
BuildRequires: gtk-doc
BuildRequires: vala
BuildRequires: systemd-rpm-macros
BuildRequires: krb5-devel >= 1.11
BuildRequires: libcom_err-devel
BuildRequires: openldap-devel >= 2.0.11
BuildRequires: pkgconfig(gio-2.0) >= 2.68
BuildRequires: pkgconfig(gio-unix-2.0) >= 2.68
BuildRequires: pkgconfig(glib-2.0) >= 2.68
BuildRequires: pkgconfig(gmodule-2.0) >= 2.68
BuildRequires: pkgconfig(goa-1.0) >= 3.8
BuildRequires: pkgconfig(gobject-introspection-1.0) >= 1.59.1
BuildRequires: pkgconfig(gtk+-3.0) >= 3.20
BuildRequires: pkgconfig(gtk4) >= 4.4
BuildRequires: pkgconfig(gweather4) >= 4.0
BuildRequires: pkgconfig(icu-i18n)
BuildRequires: pkgconfig(icu-uc)
BuildRequires: pkgconfig(json-glib-1.0) >= 1.0.4
BuildRequires: pkgconfig(krb5)
BuildRequires: pkgconfig(krb5-gssapi)
BuildRequires: pkgconfig(ldap)
BuildRequires: pkgconfig(libcanberra-gtk3)
BuildRequires: pkgconfig(libical-glib) >= 4.0.7
BuildRequires: pkgconfig(libsecret-unstable) >= 0.5
BuildRequires: pkgconfig(libsoup-3.0) >= 3.1.1
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(nspr)
BuildRequires: pkgconfig(nss) >= 3.14
BuildRequires: pkgconfig(sqlite3) >= 3.7.17
BuildRequires: pkgconfig(uuid) >= 2.0
BuildRequires: pkgconfig(webkit2gtk-4.1) >= 2.34.0
BuildRequires: pkgconfig(webkitgtk-6.0) >= 2.36.0
BuildRequires: pkgconfig(zlib)

%description
The %{name} package provides a unified backend for programs that work
with contacts, tasks, and calendar information.

It was originally developed for Evolution (hence the name), but is now used
by other packages.

%package devel
Summary: Development files for building against %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: pkgconfig(goa-1.0) >= 3.8
Requires: pkgconfig(gweather4) >= 4.0
Requires: pkgconfig(json-glib-1.0) >= 1.0.4
Requires: pkgconfig(libical-glib) >= 4.0.7
Requires: pkgconfig(libsecret-unstable) >= 0.5
Requires: pkgconfig(libsoup-3.0) >= 3.1.1
Requires: pkgconfig(sqlite3) >= 3.7.17
Requires: pkgconfig(webkit2gtk-4.1) >= 2.34.0
Requires: pkgconfig(webkitgtk-6.0) >= 2.36.0

%description devel
Development files needed for building things which link against %{name}.

%package langpacks
Summary: Translations for %{name}
BuildArch: noarch
Requires: %{name} = %{version}-%{release}

%description langpacks
This package contains translations for %{name}.

%package doc
Summary: Documentation files for %{name}
BuildArch: noarch

%description doc
This package contains developer documentation for %{name}.

%package perl
Summary: Supplemental utilities that require Perl
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: perl-interpreter

%description perl
This package contains supplemental utilities for %{name} that require Perl.

%package tests
Summary: Tests for the %{name} package
Requires: %{name}%{?_isa} = %{version}-%{release}

%description tests
The %{name}-tests package contains tests that can be used to verify
the functionality of the installed %{name} package.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_cmake \
  -DENABLE_MAINTAINER_MODE=OFF \
  -DENABLE_FILE_LOCKING=fcntl \
  -DENABLE_DOT_LOCKING=OFF \
  -DENABLE_INTROSPECTION=ON \
  -DENABLE_VALA_BINDINGS=ON \
  -DENABLE_INSTALLED_TESTS=ON \
  -DENABLE_GTK_DOC=ON \
  -DENABLE_SMIME=ON \
  -DENABLE_LARGEFILE=ON \
  -DENABLE_GOA=ON \
  -DENABLE_WEATHER=ON \
  -DENABLE_OAUTH2_WEBKITGTK=ON \
  -DENABLE_OAUTH2_WEBKITGTK4=ON \
  -DWITH_LIBDB=OFF \
  -DWITH_OPENLDAP=ON \
  -DWITH_KRB5=ON \
  -DWITH_PHONENUMBER=OFF \
  -DWITH_SYSTEMDUSERUNITDIR=%{_userunitdir} \
  -DINCLUDE_INSTALL_DIR:PATH=%{_includedir} \
  -DLIB_INSTALL_DIR:PATH=%{_libdir} \
  -DSYSCONF_INSTALL_DIR:PATH=%{_sysconfdir} \
  -DSHARE_INSTALL_PREFIX:PATH=%{_datadir} \
%if "%{?_lib}" == "lib64"
  -DLIB_SUFFIX=64 \
%endif
  -DCMAKE_C_FLAGS_RELWITHDEBINFO:STRING="-DNDEBUG -DLDAP_DEPRECATED -fPIC -I%{_includedir}/et -Wno-deprecated-declarations"
%oreon_cmake_build

%install
%oreon_cmake_install
mkdir -p %{buildroot}%{_libdir}/evolution-data-server/ui-modules
mkdir -p %{buildroot}%{_libdir}/evolution-data-server/credential-modules
find %{buildroot} -name '*.so.*' -exec chmod +x {} \;
%oreon_autosplit
python3 - %{_builddir}/%{name} << 'PY'
import sys
from pathlib import Path
base = sys.argv[1]
rules = [
    ('langpacks', ('/share/locale/',)),
    ('doc', ('/share/gtk-doc/',)),
    ('perl', ('/csv2vcard',)),
    ('tests', ('installed-tests', 'libetestserverutils')),
]
moved = {name: [] for name, _ in rules}
for suffix in ('.files', '-devel.files'):
    lst = Path(base + suffix)
    keep = []
    for line in lst.read_text().splitlines():
        item = line.split()[-1] if line else ''
        for name, needles in rules:
            if any(n in item for n in needles):
                moved[name].append(line)
                break
        else:
            keep.append(line)
    lst.write_text('\n'.join(keep) + ('\n' if keep else ''))
for name, lines in moved.items():
    Path(base + '-' + name + '.files').write_text('\n'.join(lines) + ('\n' if lines else ''))
PY

%oreon_files
%license COPYING
%doc README ChangeLog NEWS
%dir %{_libdir}/evolution-data-server/ui-modules

%oreon_files devel

%oreon_files langpacks

%oreon_files doc

%oreon_files perl

%oreon_files tests
