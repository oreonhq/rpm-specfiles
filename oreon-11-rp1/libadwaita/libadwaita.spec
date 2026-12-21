# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b1bf56239269d101a6391ad4553c910eff9cc6170b803916405477ef60a66c84
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libadwaita
Version: 1.10.0
Release: 1%{?dist}
Summary: Building blocks for modern GNOME applications
License: LGPL-2.1-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/libadwaita/1.10/libadwaita-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: sassc
BuildRequires: vala
BuildRequires: desktop-file-utils
BuildRequires: appstream
BuildRequires: gi-docgen
BuildRequires: libappstream-glib
BuildRequires: pkgconfig(glib-2.0) >= 2.89.3
BuildRequires: pkgconfig(gio-2.0) >= 2.89.3
BuildRequires: pkgconfig(gtk4) >= 4.23.1
BuildRequires: pkgconfig(fribidi)
BuildRequires: pkgconfig(gobject-introspection-1.0)
%endif

%description
Building blocks for modern GNOME applications

%package devel
Summary: Building blocks for modern GNOME applications
Requires: libadwaita%{?_isa} = %{version}-%{release}
Requires: vala
Recommends: libadwaita-doc = %{version}-%{release}

%description devel
Development files for libadwaita.

%package doc
Summary: Documentation files for libadwaita
BuildArch: noarch
Recommends: libadwaita-devel = %{version}-%{release}

%description doc
Documentation files for libadwaita.

%package demo
Summary: Demo files for libadwaita
BuildArch: noarch
Requires: libadwaita = %{version}-%{release}

%description demo
Demo files for libadwaita.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dexamples=true -Ddocumentation=true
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
    ('doc', ('/share/doc/libadwaita',)),
    ('demo', ('/share/applications/', '/share/icons/hicolor/', '/share/metainfo/')),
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

%files -f %{_builddir}/%{name}.files
%license COPYING

%files devel -f %{_builddir}/%{name}-devel.files

%files doc -f %{_builddir}/%{name}-doc.files

%files demo -f %{_builddir}/%{name}-demo.files
