# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 700b76b97695b2fab4ef8c79619c68ae57d09e0c130724791cafbd39e0eb4aef

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           exiv2
Version:        0.28.9
Release:        1%{?dist}
Summary:        Image metadata library and tools
License:        GPL-2.0-or-later AND BSD-3-Clause-No-Military-License
URL:            https://exiv2.org
Source0:        https://github.com/Exiv2/exiv2/archive/refs/tags/v%{version}.tar.gz
Patch0:         tests-no-template-exv.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  gtest-devel
BuildRequires:  pkgconfig(INIReader)
BuildRequires:  pkgconfig(expat)
BuildRequires:  pkgconfig(libbrotlidec)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(zlib)
BuildRequires: gmock-devel

%description
Exiv2 is a C++ library and a command-line utility to read, write, delete
and modify Exif, IPTC, XMP and ICC image metadata.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(exiv2) = %{version}
Provides:       cmake(exiv2) = %{version}

%description devel
Headers, pkg-config, and CMake config for exiv2.

%prep
%oreon_sha256
%autosetup -n exiv2-%{version} -p1

%build
%cmake \
  -DEXIV2_ENABLE_WEBREADY=ON \
  -DEXIV2_ENABLE_CURL=ON \
  -DEXIV2_BUILD_UNIT_TESTS=ON \
  -DEXIV2_ENABLE_DYNAMIC_RUNTIME=OFF
%cmake_build

%install
%cmake_install

%check
%ctest

%ldconfig_scriptlets

%files
%license COPYING LICENSE.txt
%doc README.md
%{_bindir}/exiv2
%{_libdir}/libexiv2.so.28*
%{_mandir}/man1/exiv2.1*

%files devel
%{_includedir}/exiv2/
%{_libdir}/libexiv2.so
%{_libdir}/pkgconfig/exiv2.pc
%{_libdir}/cmake/exiv2/

%changelog
%autochangelog
