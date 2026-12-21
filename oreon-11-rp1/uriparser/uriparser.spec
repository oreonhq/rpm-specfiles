# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5daa0757f9866af8535398e7a49278faa6af1ff81695c9280c3a5a424bb328c6
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: uriparser
Version: 1.0.3
Release: 1%{?dist}
Summary: URI parsing library - RFC 3986
License: BSD-3-Clause
URL: https://uriparser.github.io/
Source0: https://github.com/uriparser/uriparser/releases/download/uriparser-1.0.3/uriparser-1.0.3.tar.bz2

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc-c++
BuildRequires: doxygen
BuildRequires: graphviz
BuildRequires: pkgconfig(gtest)
%endif

%description
Uriparser is a strictly RFC 3986 compliant URI parsing and handling library
written in C89 ("ANSI C"). uriparser is cross-platform, fast, supports Unicode
and is licensed under the New BSD license.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Recommends: uriparser-doc = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package doc
Summary: Documentation for uriparser
BuildArch: noarch
Requires: uriparser = %{version}-%{release}

%description doc
This package contains the API documentation for uriparser.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_cmake -DURIPARSER_BUILD_TESTS=OFF -DURIPARSER_BUILD_DOCS=ON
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
    ('doc', ('/doc/uriparser',)),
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
%license COPYING.BSD-3-Clause
%doc THANKS AUTHORS ChangeLog

%files devel -f %{_builddir}/%{name}-devel.files

%files doc -f %{_builddir}/%{name}-doc.files
