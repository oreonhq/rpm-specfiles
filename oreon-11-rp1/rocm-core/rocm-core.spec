# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3fbbe95aacb3ca9613f549ecdbee457c09c686ecd524ebe19160026e2fa56248

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           rocm-core
Version:        10.1.0
Release:        1%{?dist}
Summary:        ROCm version library and path helpers
License:        MIT
URL:            https://github.com/ROCm/rocm-systems
Source0:        https://github.com/ROCm/rocm-systems/releases/download/therock-10.1/rocm-core.tar.gz#/rocm-core-%{version}.tar.gz

ExclusiveArch:  x86_64
BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++

%description
Shared library and helpers that report the ROCm version and installation path.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(rocm-core) = %{version}

%description devel
Headers and CMake config files for rocm-core.

%prep
%oreon_sha256
%autosetup -n rocm-core -p1

%build
%cmake \
  -DBUILD_SHARED_LIBS=ON \
  -DROCM_VERSION=%{version}
%cmake_build

%install
%cmake_install
rm -rf %{buildroot}%{_prefix}/.info

%ldconfig_scriptlets

%files
%license LICENSE.md
%{_libdir}/librocm-core.so.*
%{_libdir}/rocmmod
%{_libexecdir}/rocm-core/
%{_bindir}/rdhc
%{_datadir}/rdhc/

%files devel
%{_includedir}/rocm-core/
%{_libdir}/librocm-core.so
%{_libdir}/cmake/rocm-core/

%changelog
%autochangelog
