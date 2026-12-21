# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e9e95b1ee2bad52681f347993fb1a5af5cce458c5ce8a2636c9e476e4babf8e3

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check
%undefine _debugsource_packages

Name:           corrosion
Version:        0.6.1
Release:        1%{?dist}
Summary:        Tool for integrating Rust into an existing CMake project
License:        MIT
URL:            https://github.com/corrosion-rs/corrosion
Source0:        https://github.com/corrosion-rs/corrosion/archive/refs/tags/v%{version}.tar.gz#/corrosion-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  cargo
BuildRequires:  rust

Provides:       cmake(Corrosion) = %{version}
Provides:       corrosion-devel = %{version}-%{release}

%description
CMake modules that integrate Rust crates into C and C++ projects.

%prep
%oreon_sha256
%autosetup -n corrosion-%{version} -p1

%build
%cmake \
  -DCORROSION_BUILD_TESTS=ON
%cmake_build

%install
%cmake_install

%check
%if %{with check}
%ctest
%endif

%files
%license LICENSE
%doc README.md
%{_libdir}/cmake/Corrosion/
%{_datadir}/cmake/

%changelog
%autochangelog

