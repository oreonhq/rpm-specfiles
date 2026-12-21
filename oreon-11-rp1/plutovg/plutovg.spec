# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2b0d17a6e016f47b86f9c00e2cb82600041b1ea1f7d2a00c2d46ae542cbfed3c
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: plutovg
Version: 1.3.3
Release: 1%{?dist}
Summary: Tiny 2D vector graphics library in C
License: MIT AND FTL
URL: https://github.com/sammycage/plutovg
Source0: https://github.com/sammycage/plutovg/archive/v%{version}/%{name}-%{version}.tar.gz

Provides: bundled(stb_image)
Provides: bundled(stb_image_write)
Provides: bundled(stb_truetype)

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc
%endif

%description
PlutoVG is a standalone 2D vector graphics library in C.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package samples
Summary: Sample applications for plutovg
Requires: plutovg%{?_isa} = %{version}-%{release}

%description samples
This package contains sample applications for plutovg.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_cmake -DCMAKE_SKIP_RPATH=ON -DPLUTOVG_BUILD_EXAMPLES=ON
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
    ('samples', ('bin/smiley',)),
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
%license source/FTL.TXT
%doc README.md

%files devel -f %{_builddir}/%{name}-devel.files

%files samples -f %{_builddir}/%{name}-samples.files
