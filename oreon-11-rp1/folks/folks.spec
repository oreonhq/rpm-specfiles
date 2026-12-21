# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 21f44e2bdabb1ee7f8e41bb996d10ac7daf35c78c498177db0c00f580a20a914
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: folks
Version: 0.15.12
Release: 1%{?dist}
Summary: GObject contact aggregation library
License: LGPL-2.1-or-later
URL: https://wiki.gnome.org/Projects/Folks
Source0: https://download.gnome.org/sources/folks/0.15/folks-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: readline-devel
BuildRequires: vala
BuildRequires: pkgconfig(gee-0.8)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(libedataserver-1.2)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: python3-devel
%endif

%description
libfolks is a library that aggregates people from multiple sources (e.g.
Telepathy connection managers and eventually Evolution Data Server, Facebook,
etc.) to create metacontacts.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package tools
Summary: Tools for folks
Requires: folks%{?_isa} = %{version}-%{release}

%description tools
This package contains tools for importing and inspecting folks data.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dtelepathy_backend=false -Dtests=false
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
    ('tools', ('/bin/folks-',)),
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
%dir %{_libdir}/folks
%dir %{_libdir}/folks/26
%dir %{_libdir}/folks/26/backends
%license COPYING
%doc AUTHORS NEWS

%files devel -f %{_builddir}/%{name}-devel.files

%files tools -f %{_builddir}/%{name}-tools.files
