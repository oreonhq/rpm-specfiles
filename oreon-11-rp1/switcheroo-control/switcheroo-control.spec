# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash dddcb43c58acb334b529387da8f3abfee57346099dce8f438a167f5ebc34a9da
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: switcheroo-control
Version: 3.0
Release: 1%{?dist}
Summary: D-Bus service to check the availability of dual-GPU
License: GPL-3.0-or-later
URL: https://gitlab.freedesktop.org/hadess/switcheroo-control
Source0: https://gitlab.freedesktop.org/-/project/4339/uploads/14da8baf1bd4ab2b767a56f3921470f1/switcheroo-control-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: pkgconfig(glib-2.0) >= 2.56.0
BuildRequires: pkgconfig(gio-2.0) >= 2.56.0
BuildRequires: pkgconfig(gudev-1.0) >= 232
BuildRequires: pkgconfig(libdrm) >= 2.4.97
BuildRequires: pkgconfig(libdrm_nouveau) >= 2.4.97
BuildRequires: pkgconfig(libdrm_amdgpu) >= 2.4.97
BuildRequires: pkgconfig(systemd)
BuildRequires: pkgconfig(udev)
BuildRequires: gtk-doc
%endif

%description
D-Bus service to check the availability of dual-GPU

%package devel
Summary: D-Bus service to check the availability of dual-GPU
Requires: switcheroo-control%{?_isa} = %{version}-%{release}
Recommends: switcheroo-control-docs = %{version}-%{release}

%description devel
D-Bus service to check the availability of dual-GPU

%package docs
Summary: Documentation files for switcheroo-control
BuildArch: noarch
Recommends: switcheroo-control-devel = %{version}-%{release}

%description docs
This package contains developer documentation for switcheroo-control.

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
