# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash aa8d193bb887c348c419780511dd03b374f4e07af8812b6d3f80c8537cf1ef2c
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap


Name:           libultrahdr
Version:        2.0.2
Release:        %{autorelease}
Summary:        Reference codec for the Ultra HDR format
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/google/libultrahdr
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
Patch1:         remove-platform-and-architecture-detection-logic.patch
Patch2:         use-system-gtest.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires:  cmake
BuildRequires:  libjpeg-turbo-devel
BuildRequires:  gtest-devel
BuildRequires:  gmock-devel
BuildRequires:  ninja-build

Provides:       bundled(image_io)

%description
libultrahdr is an image compression library that uses gain map technology to
store and distribute HDR images. Conceptually on the encoding side, the library
accepts SDR and HDR rendition of an image and from these a Gain Map (quotient
between the two renditions) is computed. The library then uses backward
compatible means to store the base image (SDR), gain map image and some
associated metadata. Legacy readers that do not support handling the gain map
image and/or metadata, will display the base image. Readers that support the
format combine the base image with the gain map and render a high dynamic range
image on compatible displays.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package contains development files for %{name}.

%prep
%oreon_sha256
%autosetup -p1 -C
mv third_party/image_io/src/modp_b64/LICENSE third_party/image_io/src/modp_b64/LICENSE.BSD-3-Clause

%build
%cmake -DUHDR_BUILD_TESTS=ON -DUHDR_ENABLE_SYSTEM_GTEST=ON
%cmake_build

%install
%cmake_install
rm %{buildroot}%{_libdir}/libuhdr.a

%check
%ifnarch s390x
%ctest
%endif

%files
%license LICENSE third_party/image_io/src/modp_b64/LICENSE.BSD-3-Clause
%doc README.md
%{_libdir}/libuhdr.so.1{,.*}

%files devel
%{_bindir}/ultrahdr_app
%{_includedir}/ultrahdr_api.h
%{_libdir}/libuhdr.so
%{_libdir}/pkgconfig/libuhdr.pc

%changelog
%autochangelog
