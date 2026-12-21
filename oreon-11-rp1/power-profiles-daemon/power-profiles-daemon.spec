# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 90f2c95024861d9f4062abedd514084939224e7a49edd468f001af7260ec8e6c
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: power-profiles-daemon
Version: 0.30
Release: 1%{?dist}
Summary: Power profiles handling over D-Bus
License: GPL-3.0-or-later
URL: https://gitlab.freedesktop.org/upower/power-profiles-daemon
Source0: https://gitlab.freedesktop.org/upower/power-profiles-daemon/-/archive/%{version}/power-profiles-daemon-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: bash-completion
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(gudev-1.0) >= 234
BuildRequires: pkgconfig(upower-glib)
BuildRequires: pkgconfig(polkit-gobject-1) >= 0.99
BuildRequires: pkgconfig(systemd)
BuildRequires: pkgconfig(bash-completion)
BuildRequires: gtk-doc
%endif

Requires: python3-gobject

%description
Power profiles handling over D-Bus

%package devel
Summary: Power profiles handling over D-Bus
Requires: power-profiles-daemon%{?_isa} = %{version}-%{release}
Recommends: power-profiles-daemon-docs = %{version}-%{release}

%description devel
Power profiles handling over D-Bus

%package docs
Summary: Documentation files for power-profiles-daemon
BuildArch: noarch
Recommends: power-profiles-daemon-devel = %{version}-%{release}

%description docs
This package contains developer documentation for power-profiles-daemon.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dgtk_doc=true -Dtests=false -Dzshcomp=%{_datadir}/zsh/site-functions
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
    ('docs', ('/share/gtk-doc/',)),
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

%files docs -f %{_builddir}/%{name}-docs.files
