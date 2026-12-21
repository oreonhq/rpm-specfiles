# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 593888a7691f0af8aaa6e193c9e14afa86a810c0c2f27515c6d813f18733b1cd
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libpanel
Version: 1.10.4
Release: 1%{?dist}
Summary: Libpanel helps you create IDE-like applications using GTK 4 and libadwaita
License: LGPL-3.0-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/libpanel/1.10/libpanel-%{version}.tar.xz

Requires: hicolor-icon-theme

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: vala
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(gtksourceview-5) >= 5.3
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: gi-docgen
%endif

%description
Libpanel helps you create IDE-like applications using GTK 4 and libadwaita

%package devel
Summary: Libpanel helps you create IDE-like applications using GTK 4 and libadwaita
Requires: libpanel%{?_isa} = %{version}-%{release}
Recommends: libpanel-doc = %{version}-%{release}

%description devel
Libpanel helps you create IDE-like applications using GTK 4 and libadwaita

%package doc
Summary: Documentation files for libpanel
BuildArch: noarch
Recommends: libpanel-devel = %{version}-%{release}

%description doc
This package contains developer documentation for libpanel.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Ddocs=enabled
%oreon_meson_build

%install
%oreon_meson_install
rm -f %{buildroot}%{_libdir}/*.la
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
    ('doc', ('/share/doc/panel',)),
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

%files devel -f %{_builddir}/%{name}-devel.files

%files doc -f %{_builddir}/%{name}-doc.files
