# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2d00b9d033e60463bb4b160640152b3e06fe759e205f8a325ca28af91278dd84
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gtkmm4.0
Version: 4.25.0
Release: 1%{?dist}
Summary: C++ interface for the GTK graphical user interface library
License: LGPL-2.1-or-later
URL: https://www.gtkmm.org/
Source0: https://download.gnome.org/sources/gtkmm/4.25/gtkmm-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc-c++
BuildRequires: doxygen
BuildRequires: libxslt
BuildRequires: m4
BuildRequires: mm-common
BuildRequires: graphviz
BuildRequires: pkgconfig(cairomm-1.16)
BuildRequires: pkgconfig(epoxy)
BuildRequires: pkgconfig(gdk-pixbuf-2.0)
BuildRequires: pkgconfig(glibmm-2.68)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(pangomm-2.48)
%endif

%description
gtkmm provides a C++ interface to the GTK GUI library. gtkmm is free software
distributed under the GNU Library General Public License (LGPL).

Highlights include typesafe callbacks, a comprehensive set of widgets, and
widgets that are extensible via inheritance.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Recommends: gtkmm4.0-doc = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package doc
Summary: Documentation for gtkmm4.0
BuildArch: noarch
Requires: gtkmm4.0 = %{version}-%{release}
Requires: glibmm2.68-doc

%description doc
This package contains the full API documentation for gtkmm4.0.

%prep
%oreon_sha256
%autosetup -n gtkmm-%{version} -p1

%build
%oreon_meson -Dbuild-documentation=true -Dbuild-tests=false
%oreon_meson_build

%install
%oreon_meson_install
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
%oreon_filelist_devel
python3 - %{_builddir}/%{name} << 'PY'
import sys
from pathlib import Path
base = sys.argv[1]
rules = [
    ('doc', ('/share/doc/', '/share/devhelp/')),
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
%doc NEWS README*

%files devel -f %{_builddir}/%{name}-devel.files

%files doc -f %{_builddir}/%{name}-doc.files
