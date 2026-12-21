# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash bd331f930503cecadbc6ee8e101805056441bd00f3220e46e75ff7993a9ea940
%global llvm_cmake %{_libdir}/llvm23/%{_lib}/cmake/llvm
%global clang_cmake %{_libdir}/llvm23/%{_lib}/cmake/clang

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           rocr-runtime
Version:        10.1.0
Release:        1%{?dist}
Summary:        ROCr HSA runtime
License:        NCSA
URL:            https://github.com/ROCm/rocm-systems
Source0:        https://github.com/ROCm/rocm-systems/releases/download/therock-10.1/rocr-runtime.tar.gz#/rocr-runtime-%{version}.tar.gz
Patch0:         rocr-runtime-10.1.0-use-system-hsakmt.patch
Patch1:         rocr-runtime-10.1.0-resume-timestamps.patch
Patch2:         rocr-runtime-10.1.0-device-lib-path.patch

ExclusiveArch:  x86_64
BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  clang
BuildRequires:  clang-devel
BuildRequires:  lld
BuildRequires:  llvm
BuildRequires:  llvm-devel
BuildRequires:  xxd
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(libelf)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libdrm_amdgpu)
%ifarch x86_64
BuildRequires:  roct-thunk-devel
BuildRequires:  rocm-device-libs
%endif
BuildRequires:  rocm-cmake

Requires:       roct-thunk%{?_isa} = %{version}-%{release}
Requires:       rocm-device-libs
Provides:       hsa-rocr = %{version}-%{release}
Provides:       rocm-runtime = %{version}-%{release}

%description
Heterogeneous System Architecture runtime (libhsa-runtime64) for ROCm.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       roct-thunk-devel%{?_isa}
Provides:       hsa-rocr-devel = %{version}-%{release}
Provides:       rocm-runtime-devel = %{version}-%{release}
Provides:       cmake(hsa-runtime64) = %{version}

%description devel
Headers and CMake config files for the ROCr HSA runtime.

%prep
%oreon_sha256
%autosetup -n rocr-runtime -p1

%build
%cmake \
  -DCMAKE_C_COMPILER=%{_bindir}/clang \
  -DCMAKE_CXX_COMPILER=%{_bindir}/clang++ \
  -DCMAKE_PREFIX_PATH="%{_libdir}/llvm23;%{_prefix}" \
  -DLLVM_DIR=%{llvm_cmake} \
  -DClang_DIR=%{clang_cmake} \
  -DBUILD_SHARED_LIBS=ON \
  -DCMAKE_DISABLE_FIND_PACKAGE_rocprofiler-register=ON \
  -DROCM_DEVICE_LIB_PATH=%{_prefix}/lib/amdgcn/bitcode
%cmake_build

%install
%cmake_install

%ldconfig_scriptlets

%files
%license LICENSE.txt
%{_docdir}/rocr/
%{_libdir}/libhsa-runtime64.so.*

%files devel
%{_includedir}/hsa/
%{_libdir}/libhsa-runtime64.so
%{_libdir}/cmake/hsa-runtime64/

%changelog
%autochangelog
