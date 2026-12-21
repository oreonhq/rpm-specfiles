# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash bd331f930503cecadbc6ee8e101805056441bd00f3220e46e75ff7993a9ea940

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           roct-thunk
Version:        10.1.0
Release:        1%{?dist}
Summary:        Thunk interface to the AMDKFD kernel driver
License:        NCSA
URL:            https://github.com/ROCm/rocm-systems
Source0:        https://github.com/ROCm/rocm-systems/releases/download/therock-10.1/rocr-runtime.tar.gz#/rocr-runtime-%{version}.tar.gz
Patch0:         roct-thunk-interface-10.1.0-functions.patch

ExclusiveArch:  x86_64
BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(numa)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libdrm_amdgpu)

Provides:       hsakmt = %{version}-%{release}
Provides:       libhsakmt = %{version}-%{release}
Provides:       roct-thunk-interface = %{version}-%{release}

%description
User-space thunk library (libhsakmt) used by the ROCr runtime to talk to the
AMDKFD kernel driver.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig(libdrm)
Requires:       pkgconfig(libdrm_amdgpu)
Requires:       pkgconfig(numa)
Provides:       hsakmt-devel = %{version}-%{release}
Provides:       libhsakmt-devel = %{version}-%{release}
Provides:       pkgconfig(libhsakmt) = %{version}
Provides:       cmake(hsakmt) = %{version}

%description devel
Headers, pkg-config, and CMake files for the AMDKFD thunk library.

%prep
%oreon_sha256
%setup -q -n rocr-runtime
pushd libhsakmt
%autopatch -p1
sed -i 's/get_version ( "1.0.0" )/get_version ( "%{version}" )/' CMakeLists.txt
sed -i 's/add_library (${HSAKMT_TARGET} STATIC "")/add_library (${HSAKMT_TARGET} SHARED "")/' CMakeLists.txt
popd

%build
cd libhsakmt
%cmake \
  -DBUILD_SHARED_LIBS=ON
%cmake_build

%install
cd libhsakmt
%cmake_install

%ldconfig_scriptlets

%files
%license LICENSE.txt
%{_libdir}/libhsakmt.so.*

%files devel
%{_includedir}/hsakmt/
%{_libdir}/libhsakmt.so
%{_libdir}/pkgconfig/libhsakmt.pc
%{_libdir}/cmake/hsakmt/

%changelog
%autochangelog
