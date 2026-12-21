# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 589eca89b437006edf3755478df037c740a2a84cfa5d202dbad6095e828e2488
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libpeas
Version: 2.2.1
Release: 1%{?dist}
Summary: Plug-ins implementation convenience library
License: LGPL-2.1-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/libpeas/2.2/libpeas-%{version}.tar.xz


BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gettext
BuildRequires: gjs
BuildRequires: python3-gobject
BuildRequires: gi-docgen
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gjs-1.0)
BuildRequires: pkgconfig(gmodule-2.0)
BuildRequires: pkgconfig(gobject-2.0)
BuildRequires: python3-devel
BuildRequires: libxml2
BuildRequires: pkgconfig(glib-2.0) >= 2.86
BuildRequires: pkgconfig(gio-2.0) >= 2.86
BuildRequires: pkgconfig(gmodule-2.0) >= 2.86
BuildRequires: pkgconfig(gobject-2.0) >= 2.86
BuildRequires: pkgconfig(girepository-2.0) >= 2.86
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gjs-1.0) >= 1.77.1
BuildRequires: pkgconfig(python3-embed)
BuildRequires: vala
BuildRequires: pkgconfig(pygobject-3.0)
%endif

%description
libpeas is a convenience library making adding plug-ins support
to glib-based applications.

%package loader-gjs
Summary: GJS loader for libpeas
Requires: libpeas%{?_isa} = %{version}-%{release}
Requires: gjs

%description loader-gjs
This package contains the GJS loader that is needed to
run JavaScript plugins that use libpeas.

%package loader-python
Summary: Python loader for libpeas
Requires: libpeas%{?_isa} = %{version}-%{release}
Requires: python3-gobject

%description loader-python
This package contains the Python loader that is needed to
run Python plugins that use libpeas.

%package devel
Summary: Development files for libpeas
Requires: libpeas%{?_isa} = %{version}-%{release}
Recommends: libpeas-doc = %{version}-%{release}

%description devel
This package contains development libraries and header files
that are needed to write applications that use libpeas.

%package doc
Summary: Documentation files for libpeas
BuildArch: noarch
Recommends: libpeas-devel = %{version}-%{release}

%description doc
This package contains developer documentation for libpeas.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dgtk_doc=true -Dlua51=false -Dvapi=true
%oreon_meson_build

%install
%oreon_meson_install
%oreon_filelist_devel
python3 - %{_builddir}/%{name} << 'PY'
import sys
from pathlib import Path
base = sys.argv[1]
rules = [
    ('loader-gjs', ('libgjsloader.so',)),
    ('loader-python', ('libpythonloader.so',)),
    ('doc', ('/share/doc/libpeas',)),
    ('devel', ('/share/gir-1.0/', '/share/vala/')),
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
    out = Path(base + '-' + name + '.files')
    prev = out.read_text().splitlines() if name == 'devel' and out.exists() else []
    out.write_text('\n'.join(prev + lines) + ('\n' if prev + lines else ''))
PY

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc AUTHORS NEWS README.md

%files loader-gjs -f %{_builddir}/%{name}-loader-gjs.files

%files loader-python -f %{_builddir}/%{name}-loader-python.files

%files doc -f %{_builddir}/%{name}-doc.files

%files devel -f %{_builddir}/%{name}-devel.files
