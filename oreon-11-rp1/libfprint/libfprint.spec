# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash edc90e02f330a7595ceaf37f2c6ec32ed43541347fe936d3273b0bb2524fd19c
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libfprint
Version: 1.94.100
Release: 1%{?dist}
Summary: Fingerprint reader library
License: LGPL-2.1-or-later
URL: https://gitlab.freedesktop.org/libfprint/libfprint
Source0: https://gitlab.freedesktop.org/libfprint/libfprint/-/archive/v%{version}/libfprint-v%{version}.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gobject-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(gudev-1.0)
BuildRequires: pkgconfig(gusb) >= 0.2.0
BuildRequires: pkgconfig(pixman-1)
BuildRequires: pkgconfig(openssl) >= 3.0
BuildRequires: pkgconfig(udev)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: gtk-doc
BuildRequires: pkgconfig(cairo)
%endif

%description
Fingerprint reader library

%package devel
Summary: Fingerprint reader library
Requires: libfprint%{?_isa} = %{version}-%{release}

%description devel
Fingerprint reader library

%package tests
Summary: Tests for the libfprint package
Requires: libfprint%{?_isa} = %{version}-%{release}

%description tests
The libfprint-tests package contains tests that can be used to verify
the functionality of the installed libfprint package.

%prep
%oreon_sha256
%autosetup -n libfprint-v%{version} -p1

%build
%oreon_meson -Ddrivers=all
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
    ('tests', ('installed-tests',)),
    ('devel', ('/share/gtk-doc/',)),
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

%files tests -f %{_builddir}/%{name}-tests.files
