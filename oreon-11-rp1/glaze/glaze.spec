# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 17dba19ae63ae48f94994f00d49d5cb3c8f1306db1046c534c4828662490b7d4
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: glaze
Version: 7.2.0
Release: 1%{?dist}
Summary: Header-only C++ JSON and binary serialization library
License: MIT
URL: https://github.com/stephenberry/glaze
Source0: https://github.com/stephenberry/glaze/archive/v7.2.0/glaze-7.2.0.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc-c++
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
%endif

%description
Glaze reads and writes JSON and other formats directly from C++ structs
using compile-time reflection. It is a header-only library.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_cmake \
  -DCMAKE_SKIP_RPATH=ON \
  -Dglaze_DEVELOPER_MODE=OFF
%oreon_cmake_build

%install
%oreon_cmake_install
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license LICENSE
