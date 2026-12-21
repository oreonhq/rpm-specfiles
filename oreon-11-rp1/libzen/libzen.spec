# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash eb237d7d3dca6dc6ba068719420a27de0934a783ccaeb2867562b35af3901e2d
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libzen
Version: 0.4.41
Release: 1%{?dist}
Summary: C++ utility library
License: Zlib
URL: https://github.com/MediaArea/ZenLib
Source0: https://mediaarea.net/download/source/libzen/%{version}/libzen_%{version}.tar.bz2

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc-c++
BuildRequires: doxygen
BuildRequires: pkgconfig(zlib)
%endif

%description
ZenLib is a C++ utility library. It includes classes for handling strings,
configuration, bit streams, threading, translation, and cross-platform
functions.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Recommends: libzen-doc = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package doc
Summary: Documentation files for libzen
BuildArch: noarch

%description doc
The libzen-doc package contains documentation for
developing applications that use libzen.

%prep
%oreon_sha256
%autosetup -n ZenLib -p1

%build
export CMAKE_POLICY_VERSION_MINIMUM=3.5
(cd Source/Doc && doxygen -u Doxyfile && doxygen Doxyfile)
cp Source/Doc/*.html .
cd Project/CMake
%oreon_cmake
%oreon_cmake_build

%install
cd Project/CMake
%oreon_cmake_install
cd -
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
    ('doc', ('/share/doc/',)),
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
%license License.txt
%doc History.txt ReadMe.txt

%files devel -f %{_builddir}/%{name}-devel.files

%files doc
%doc Documentation.html
%doc Doc
