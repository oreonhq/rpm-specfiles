# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 41f20e6d6176b72590af63552b232d83f2fffdd77ecfaa5eaf32c5a4a86fad64
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-bluetooth
Version: 47.2
Release: 1%{?dist}
Summary: Bluetooth graphical utilities and libraries for GNOME
License: GPL-2.0-or-later AND LGPL-2.1-or-later
URL: https://gitlab.gnome.org/GNOME/gnome-bluetooth
Source0: https://download.gnome.org/sources/gnome-bluetooth/47/gnome-bluetooth-%{version}.tar.xz

Requires: bluez >= 5.0
Requires: bluez-obexd
Requires: gtk4
Requires: libadwaita
Requires: upower

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gsound)
BuildRequires: pkgconfig(gtk4) >= 4.15.2
BuildRequires: pkgconfig(libadwaita-1) >= 1.6
BuildRequires: pkgconfig(libnotify) >= 0.7.0
BuildRequires: pkgconfig(libudev)
BuildRequires: pkgconfig(upower-glib) >= 0.99.14
BuildRequires: libxml2
BuildRequires: desktop-file-utils
BuildRequires: gtk-doc
%endif

%description
gnome-bluetooth provides the Bluetooth libraries and graphical utilities for GNOME, including the pairing and file sending dialogs used by the GNOME Shell and Settings.

%package devel
Summary: Development files for gnome-bluetooth
Requires: gnome-bluetooth%{?_isa} = %{version}-%{release}
Recommends: gnome-bluetooth-doc = %{version}-%{release}

%description devel
The gnome-bluetooth-devel package contains libraries and header files for
developing applications that use gnome-bluetooth.

%package doc
Summary: Documentation files for gnome-bluetooth
BuildArch: noarch
Recommends: gnome-bluetooth-devel = %{version}-%{release}

%description doc
This package contains developer documentation for gnome-bluetooth.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dgtk_doc=true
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
    ('doc', ('/share/gtk-doc/',)),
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
%license COPYING COPYING.LIB

%files devel -f %{_builddir}/%{name}-devel.files

%files doc -f %{_builddir}/%{name}-doc.files
