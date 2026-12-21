# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 49d5cfe772d3aa10cd4879f2f6e189f5083c08e4c8ea01bf3d5b87c97dfca7d2
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: plutosvg
Version: 0.0.8
Release: 1%{?dist}
Summary: Tiny SVG rendering library in C
License: MIT
URL: https://github.com/sammycage/plutosvg
Source0: https://github.com/sammycage/plutosvg/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc
BuildRequires: pkgconfig(freetype2)
BuildRequires: pkgconfig(plutovg)
%endif

%description
PlutoSVG is a compact and efficient SVG rendering library written in C.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: plutovg-devel%{?_isa}
%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package samples
Summary: Sample applications for plutosvg
Requires: plutosvg%{?_isa} = %{version}-%{release}

%description samples
This package contains sample applications for plutosvg.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_cmake -DCMAKE_SKIP_RPATH=ON -DPLUTOSVG_BUILD_EXAMPLES=ON -DPLUTOSVG_ENABLE_FREETYPE=ON
%oreon_cmake_build

%install
%oreon_cmake_install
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
    ('samples', ('plutosvg_',)),
]
moved = {name: [] for name, _ in rules}
for suffix in ('.files', '-devel.files'):
    lst = Path(base + suffix)
    if not lst.exists():
        continue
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
%license LICENSE
%doc README.md

%files devel -f %{_builddir}/%{name}-devel.files

%files samples -f %{_builddir}/%{name}-samples.files
