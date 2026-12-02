# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 74852198877dc2fdebdc4e5e9bd074018bf8ee03a13de139bfe41f4585b2f5b9

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global _lto_cflags %{nil}

Name:           unittest-cpp
Version:        2.0.0
Release:        1%{?dist}
Summary:        Lightweight unit testing framework for C++
License:        MIT
URL:            https://github.com/unittest-cpp/unittest-cpp
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
Patch0:         unittest-cpp-gnudir.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf

%description
UnitTest++ is a lightweight unit testing framework for C++.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
  -DUTPP_INCLUDE_TESTS_IN_BUILD=ON
%cmake_build

%install
%cmake_install

%check
%cmake_build --target TestUnitTest++

%files
%license LICENSE
%doc README.md
%{_libdir}/libUnitTest++.a
%{_includedir}/UnitTest++/
%{_libdir}/pkgconfig/UnitTest++.pc
%{_libdir}/cmake/UnitTest++/

%changelog
%autochangelog
