# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash db317aadb90366b61af0fd93b0ccf3cefe70a18e4e37c23744d968ea6f900654
%global llvm_cmake %{_libdir}/llvm23/%{_lib}/cmake/llvm
%global clang_cmake %{_libdir}/llvm23/%{_lib}/cmake/clang

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           rocm-comgr
Version:        10.1.0
Release:        1%{?dist}
Summary:        ROCm code object manager
License:        Apache-2.0 WITH LLVM-exception
URL:            https://github.com/ROCm/llvm-project
Source0:        https://github.com/ROCm/llvm-project/archive/therock-10.1.tar.gz#/llvm-project-%{version}.tar.gz
Patch0:         rocm-comgr-6.4.1-extend-isa-compatibility-check.patch
Patch1:         rocm-comgr-6.1.0-dont-add-nogpulib.patch
Patch2:         rocm-comgr-10.1.0-llvm-23-compat.patch
Patch3:         rocm-comgr-10.1.0-llvm-23-gpu-rdc.patch
Patch4:         rocm-comgr-10.1.0-test-llvm-dylib.patch

ExclusiveArch:  x86_64
BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  python3
BuildRequires:  clang
BuildRequires:  clang-devel
BuildRequires:  lld
BuildRequires:  lld-devel
BuildRequires:  llvm-devel
BuildRequires:  rocm-cmake
BuildRequires:  rocm-device-libs

Requires:       rocm-device-libs
Requires:       hipcc
Provides:       comgr = %{version}
Provides:       amd-comgr = %{version}

%description
Library that compiles, links, and inspects AMDGPU code objects at runtime.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       rocm-device-libs
Provides:       cmake(amd_comgr) = %{version}

%description devel
Headers and CMake config files for the ROCm code object manager.

%prep
%oreon_sha256
%setup -q -n llvm-project-therock-10.1
pushd amd/comgr
%autopatch -p1
popd

%build
cd amd/comgr
%cmake \\
  -DCMAKE_C_COMPILER=%{_bindir}/clang \\
  -DCMAKE_CXX_COMPILER=%{_bindir}/clang++ \\
  -DCMAKE_PREFIX_PATH="%{_libdir}/llvm23;%{_prefix}" \\
  -DLLVM_DIR=%{llvm_cmake} \\
  -DClang_DIR=%{clang_cmake} \\
  -DCOMGR_DISABLE_SPIRV=ON \\
  -DBUILD_TESTING=OFF \\
  -DBUILD_SHARED_LIBS=ON
%cmake_build

%install
cd amd/comgr
%cmake_install

%ldconfig_scriptlets

%files
%license amd/comgr/LICENSE.txt
%doc amd/comgr/README.md
%{_libdir}/libamd_comgr.so.*

%files devel
%{_includedir}/amd_comgr/
%{_libdir}/libamd_comgr.so
%{_libdir}/cmake/amd_comgr/

%changelog
%autochangelog
