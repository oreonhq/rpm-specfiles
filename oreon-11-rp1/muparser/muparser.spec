# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 20b43cc68c655665db83711906f01b20c51909368973116dfc8d7b3c4ddb5dd4
%global debug_package %{nil}

Name: muparser
Version: 2.3.5
Release: 2%{?dist}
Summary: Fast math expression parser library
License: BSD-2-Clause
URL: https://github.com/beltoforion/muparser
Source0: https://github.com/beltoforion/muparser/archive/v2.3.5/muparser-2.3.5.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: gcc-c++

%description
muparser parses and evaluates mathematical expressions given as strings
at runtime, with user-defined variables, constants and functions.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_cmake \
  -DCMAKE_INSTALL_LIBDIR=%{_lib} \
  -DCMAKE_INSTALL_INCLUDEDIR=include \
  -DCMAKE_SKIP_RPATH=ON \
  -DBUILD_STATIC_LIBS=OFF
%oreon_cmake_build

%install
%oreon_cmake_install
%oreon_filelist

%check
export LD_LIBRARY_PATH=$PWD/oreon-build
%oreon_ctest

%files -f %{_builddir}/%{name}.files
%license LICENSE
