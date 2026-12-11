# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1809eda411c9156ca0b66e79acbfc198fd443aa77077fc113d334e545e8880b4
%global source1_hash 777eef65d8fcf38baf17401097396dbdf5e9d07ba7f9d24268e8f8fa73f6688d
%global llvm_cmake %{_libdir}/llvm23/%{_lib}/cmake/llvm
%global clang_cmake %{_libdir}/llvm23/%{_lib}/cmake/clang
%global _lto_cflags %{nil}

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           rocm-hip
Version:        10.1.0
Release:        1%{?dist}
Summary:        Heterogeneous-compute Interface for Portability
License:        MIT
URL:            https://github.com/ROCm/hip
Source0:        https://github.com/ROCm/rocm-systems/releases/download/therock-10.1/clr.tar.gz#/rocm-clr-%{version}.tar.gz
Source1:        https://github.com/ROCm/rocm-systems/releases/download/therock-10.1/hip.tar.gz#/hip-%{version}.tar.gz
Patch0:         hip-6.3.0-no-isystem-usr-include.patch
Patch1:         hip-7.1.0-no-hipother-install.patch
Patch2:         hip-7.2.0-noinline-fixes.patch
Patch3:         hip-10.1.0-aligned-new.patch

ExclusiveArch:  x86_64
BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  clang
BuildRequires:  clang-devel
BuildRequires:  lld
BuildRequires:  llvm
BuildRequires:  llvm-devel
BuildRequires:  python3
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(opengl)
BuildRequires:  pkgconfig(xproto)
BuildRequires:  rocm-cmake
BuildRequires:  rocm-core-devel
BuildRequires:  rocm-device-libs
BuildRequires:  rocm-comgr-devel
BuildRequires:  rocr-runtime-devel
BuildRequires:  roct-thunk-devel
BuildRequires:  hipcc
BuildRequires:  rocminfo

Requires:       rocm-core%{?_isa}
Requires:       rocm-device-libs
Requires:       rocm-comgr%{?_isa}
Requires:       rocr-runtime%{?_isa}
Requires:       roct-thunk%{?_isa}
Requires:       hipcc
Requires:       rocminfo
Provides:       hip = %{version}-%{release}

%description
HIP runtime and compiler interface for compiling and running GPU programs on
AMD hardware.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       rocm-comgr-devel%{?_isa}
Requires:       rocr-runtime-devel%{?_isa}
Requires:       rocm-device-libs
Requires:       hipcc
Provides:       rocm-hip-devel = %{version}-%{release}
Provides:       hip-devel = %{version}-%{release}
Provides:       cmake(hip) = %{version}
Provides:       cmake(hip-lang) = %{version}
Provides:       cmake(hiprtc) = %{version}

%description devel
Headers and CMake config files for HIP on AMD GPUs.

%prep
%oreon_sha256
%setup -q -b 1 -n clr
%autopatch -p1
sed -e "s:# Search for HIP installation:set(HIP_ROOT_DIR \"%{_prefix}\"):" \
    -e "s:#Set HIP_CLANG_PATH:set(HIP_CLANG_PATH \"%{_libdir}/llvm23/bin\"):" \
    -i %{_builddir}/hip/cmake/FindHIP.cmake
sed -e "s/ -Werror//g" -i hipamd/src/CMakeLists.txt
sed -e "/asan COMPONENT asan/d" -i hipamd/packaging/CMakeLists.txt
sed -e "s/@HIP_INSTALLS_HIPCC@/ON/g" -i hipamd/hip-config.cmake.in
sed -e "s/NOT \${HIPCC_BIN_DIR}/INSTALL_HIPCC AND NOT \${HIPCC_BIN_DIR}/" -i hipamd/CMakeLists.txt

%build
export CFLAGS="%{optflags} -fno-strict-aliasing -DNDEBUG"
export CXXFLAGS="%{optflags} -fno-strict-aliasing -DNDEBUG"
export LDFLAGS="%{build_ldflags} -Wl,--undefined-version"
%cmake \
  -DCMAKE_C_COMPILER=%{_bindir}/clang \
  -DCMAKE_CXX_COMPILER=%{_bindir}/clang++ \
  -DCMAKE_PREFIX_PATH="%{_libdir}/llvm23;%{_prefix}" \
  -DLLVM_DIR=%{llvm_cmake} \
  -DClang_DIR=%{clang_cmake} \
  -Dclang=%{_libdir}/llvm23/bin/clang \
  -Dllvm-mc=%{_libdir}/llvm23/bin/llvm-mc \
  -DCMAKE_SKIP_RPATH=ON \
  -D__HIP_ENABLE_PCH=OFF \
  -DCLR_BUILD_HIP=ON \
  -DCLR_BUILD_OCL=OFF \
  -DHIP_COMMON_DIR=%{_builddir}/hip \
  -DHIP_ENABLE_ROCPROFILER_REGISTER=OFF \
  -DHIPCC_BIN_DIR=%{_bindir} \
  -DROCM_PATH=%{_prefix} \
  -DCMAKE_DISABLE_FIND_PACKAGE_Git=ON \
  -DCMAKE_DISABLE_FIND_PACKAGE_rocprofiler-register=ON \
  -DHIP_PLATFORM=amd \
  -DOpenGL_GL_PREFERENCE=GLVND \
  -DUSE_PROF_API=OFF \
  -DBUILD_SHARED_LIBS=ON
%cmake_build

%install
%cmake_install
rm -f %{buildroot}%{_bindir}/hipcc %{buildroot}%{_bindir}/hipconfig
rm -f %{buildroot}%{_bindir}/*.bat
install -D -m755 %{_builddir}/hip/bin/hipcc_cmake_linker_helper %{buildroot}%{_bindir}/hipcc_cmake_linker_helper
install -D -m755 %{_builddir}/hip/bin/hipdemangleatp %{buildroot}%{_bindir}/hipdemangleatp

%ldconfig_scriptlets

%files
%license LICENSE.md %{_builddir}/hip/LICENSE.md
%{_libdir}/libamdhip64.so.*
%{_libdir}/libhiprtc.so.*
%{_libdir}/libhiprtc-builtins.so.*
%{_libdir}/.hipInfo
%{_bindir}/hrr-playback
%{_bindir}/hipcc_cmake_linker_helper
%{_bindir}/hipdemangleatp

%files devel
%{_includedir}/hip/
%{_libdir}/libamdhip64.so
%{_libdir}/libhiprtc.so
%{_libdir}/libhiprtc-builtins.so
%{_libdir}/cmake/hip/
%{_libdir}/cmake/hip-lang/
%{_libdir}/cmake/hiprtc/
%{_datadir}/hip/

%changelog
%autochangelog
