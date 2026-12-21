# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4ff41d1474e501d3baeced4c989d154338206ac16471e614376496b63fe252d1
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libsigc++30
Version: 3.8.1
Release: 1%{?dist}
Summary: Typesafe callback system for standard C++
License: LGPL-2.1-or-later
URL: https://github.com/libsigcplusplus/libsigcplusplus
Source0: https://github.com/libsigcplusplus/libsigcplusplus/releases/download/3.8.1/libsigc++-3.8.1.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc-c++
BuildRequires: doxygen
BuildRequires: libxslt
BuildRequires: m4
BuildRequires: mm-common
BuildRequires: graphviz
BuildRequires: docbook-style-xsl
BuildRequires: perl-interpreter
%endif

%description
libsigc++ implements a typesafe callback system for standard C++. It allows you to
define signals and to connect those signals to any callback function, either
global or a member function, regardless of whether it is a plain function or a
member function of any class.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Recommends: libsigc++30-doc = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package doc
Summary: Documentation for libsigc++30
BuildArch: noarch
Requires: libsigc++30 = %{version}-%{release}

%description doc
This package contains the full API documentation for libsigc++30.

%prep
%oreon_sha256
%autosetup -n libsigc++-%{version} -p1

%build
%oreon_meson -Dbuild-documentation=true -Dbuild-examples=false -Dbuild-tests=false
%oreon_meson_build

%install
%oreon_meson_install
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
    ('doc', ('/share/doc/', '/share/devhelp/')),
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
%doc NEWS README*

%files devel -f %{_builddir}/%{name}-devel.files

%files doc -f %{_builddir}/%{name}-doc.files
