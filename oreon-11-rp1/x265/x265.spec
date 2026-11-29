# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 40b1ea0453e0309f0eba934e0ddf533f8f6295966679e8894e8f1c1c8d5e1210
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global somajor 216
%global _vpath_srcdir source

Name:           x265
Version:        4.2
Release:        %{autorelease}
Summary:        Library and command line tool for encoding H.265/HEVC video streams

License:        GPL-2.0-or-later
URL:            https://www.x265.org/
Source0:        https://github.com/Multicorewareinc/x265/releases/download/%{version}/x265_%{version}.tar.gz
Patch0:         x265-json11-include-cstdint.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  nasm >= 2.13
BuildRequires:  pkgconfig(numa)

Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description
x265 is a free software library and command line application for encoding
video streams into the H.265/HEVC compression format.

%package        libs
Summary:        Library for encoding H.265/HEVC video streams

%description    libs
This package provides the x265 shared library for encoding video streams into
the H.265/HEVC compression format, with 8-bit, 10-bit and 12-bit encoders
linked together.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use the x265 library.

%prep
%oreon_sha256
%autosetup -p1 -n x265_%{version}

%build
common_args=(
 -GNinja
 -DCMAKE_POLICY_VERSION_MINIMUM=3.5
 -DENABLE_PIC=1
 -DGIT_ARCHETYPE=1
 -DENABLE_HDR10_PLUS=TRUE
%ifarch x86_64
 -DENABLE_ASSEMBLY=ON
 -DCMAKE_ASM_NASM_FLAGS=-w-macro-params-legacy
%endif
%ifarch aarch64
 -DENABLE_ASSEMBLY=ON
%endif
 -Wno-dev
)

%global _vpath_builddir build-12
%cmake "${common_args[@]}" \
 -DENABLE_CLI=OFF \
 -DENABLE_SHARED=OFF \
 -DEXPORT_C_API=OFF \
 -DHIGH_BIT_DEPTH=ON \
 -DMAIN12=ON
%cmake_build

%global _vpath_builddir build-10
%cmake "${common_args[@]}" \
 -DENABLE_CLI=OFF \
 -DENABLE_SHARED=OFF \
 -DEXPORT_C_API=OFF \
 -DHIGH_BIT_DEPTH=ON \
 -DMAIN12=OFF
%cmake_build

mkdir -p build
ln -s ../build-12/libx265.a build/libx265_main12.a
ln -s ../build-10/libx265.a build/libx265_main10.a

%global _vpath_builddir build
%cmake "${common_args[@]}" \
 -DENABLE_SHARED=ON \
 -DEXTRA_LIB="libx265_main10.a;libx265_main12.a" \
 -DEXTRA_LINK_FLAGS="-L${PWD}/build" \
 -DLINKED_10BIT=TRUE \
 -DLINKED_12BIT=TRUE
%cmake_build

%install
%global _vpath_builddir build
%cmake_install
rm -f %{buildroot}%{_libdir}/*.a

%files
%license COPYING
%doc readme.rst
%{_bindir}/x265

%files libs
%license COPYING
%{_libdir}/libx265.so.%{somajor}
%{_libdir}/libhdr10plus.so

%files devel
%{_includedir}/hdr10plus.h
%{_includedir}/x265.h
%{_includedir}/x265_config.h
%{_libdir}/libx265.so
%{_libdir}/pkgconfig/x265.pc

%changelog
%autochangelog
