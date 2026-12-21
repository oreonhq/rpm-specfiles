# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d972a35ef525c2d8aacc6d8dd47ac9379d9abf8166cdae93b2e385f287476918
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libcue
Version: 2.4.4
Release: 1%{?dist}
Summary: Cue sheet parser library
License: GPL-2.0-only AND BSD-2-Clause
URL: https://github.com/lipnitsk/libcue
Source0: https://github.com/lipnitsk/libcue/archive/v2.4.4/libcue-2.4.4.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: bison
BuildRequires: flex
BuildRequires: gcc-c++
%endif

%description
Libcue is a library for parsing cue sheets, which describe the layout of
an audio CD.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_cmake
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

%files -f %{_builddir}/%{name}.files
%license LICENSE
%doc ChangeLog README.md

%files devel -f %{_builddir}/%{name}-devel.files
