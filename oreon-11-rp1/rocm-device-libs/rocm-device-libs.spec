# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash db317aadb90366b61af0fd93b0ccf3cefe70a18e4e37c23744d968ea6f900654
%global llvm_cmake %{_libdir}/llvm23/%{_lib}/cmake/llvm
%global clang_cmake %{_libdir}/llvm23/%{_lib}/cmake/clang
%global debug_package %{nil}

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           rocm-device-libs
Version:        10.1.0
Release:        1%{?dist}
Summary:        AMDGPU bitcode libraries for ROCm
License:        NCSA
URL:            https://github.com/ROCm/llvm-project
Source0:        https://github.com/ROCm/llvm-project/archive/therock-10.1.tar.gz#/llvm-project-%{version}.tar.gz
Patch0:         rocm-device-libs-6.2.0-test-bitcode-dir.patch
Patch1:         rocm-device-libs-10.1.0-update-stale-tests.patch

ExclusiveArch:  x86_64
BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  python3
BuildRequires:  clang
BuildRequires:  clang-devel
BuildRequires:  clang-resource-filesystem
BuildRequires:  lld
BuildRequires:  llvm-devel
BuildRequires:  rocm-cmake

Requires:       clang-resource-filesystem
Provides:       cmake(AMDDeviceLibs) = %{version}

%description
Bitcode libraries used by HIP and the AMDGPU toolchain to compile device code.

%prep
%oreon_sha256
%setup -q -n llvm-project-therock-10.1
pushd amd/device-libs
%autopatch -p1
popd

%build
cd amd/device-libs
%cmake \
  -DCMAKE_C_COMPILER=%{_bindir}/clang \
  -DCMAKE_CXX_COMPILER=%{_bindir}/clang++ \
  -DCMAKE_PREFIX_PATH="%{_libdir}/llvm23;%{_prefix}" \
  -DLLVM_DIR=%{llvm_cmake} \
  -DClang_DIR=%{clang_cmake} \
  -DROCM_DEVICE_LIBS_BITCODE_INSTALL_LOC_NEW=lib/amdgcn
%cmake_build

%install
cd amd/device-libs
%cmake_install
rm -rf %{buildroot}%{_docdir}/rocm-device-libs
mkdir -p %{buildroot}%{_prefix}/lib/clang/23/lib
ln -s %{_prefix}/lib/amdgcn %{buildroot}%{_prefix}/lib/clang/23/lib/amdgcn

%check
test -n "$(find amd/device-libs/%{_vpath_builddir} -name '*.bc' -print -quit)"

%files
%license amd/device-libs/LICENSE.TXT
%{_prefix}/lib/amdgcn/
%{_prefix}/lib/clang/23/lib/amdgcn
%{_libdir}/cmake/AMDDeviceLibs/

%changelog
%autochangelog
