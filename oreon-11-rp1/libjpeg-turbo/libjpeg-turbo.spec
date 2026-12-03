# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6f5819c51649bce2571a23b1b0cd41eae2f57fc3f8908c7ec9e7047efb65ca13

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: libjpeg-turbo
Version: 3.2.1
Release: 1%{?dist}
Summary: SIMD-accelerated JPEG image codec
License: IJG AND BSD-3-Clause AND Zlib
URL: https://github.com/libjpeg-turbo/libjpeg-turbo
# The release tarball has the same contents as the tag archive
Source0: https://github.com/libjpeg-turbo/libjpeg-turbo/archive/%{version}/libjpeg-turbo-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: cmake
BuildRequires: nasm
BuildRequires: make

Provides: libjpeg = 6b-47%{?dist}
Provides: libjpeg%{?_isa} = 6b-47%{?dist}
# 3.2 builds in-tree copies of libspng and zlib for PNG I/O in the tools
Provides: bundled(libspng) = 0.7.4
Provides: bundled(zlib) = 1.3.2

%description
libjpeg-turbo is a JPEG image codec that uses SIMD instructions.

%package devel
Summary: Development files for libjpeg-turbo
Requires: %{name}%{?_isa} = %{version}-%{release}
Provides: libjpeg-devel = 6b-47%{?dist}
Provides: pkgconfig(libjpeg) = %{version}
Provides: pkgconfig(libturbojpeg) = %{version}

%description devel
Headers and libraries for libjpeg-turbo.

%package utils
Summary: Utilities for manipulating JPEG images
Requires: %{name}%{?_isa} = %{version}-%{release}

%description utils
Command line tools for JPEG images.

%prep
%oreon_sha256
%autosetup -p1 -n libjpeg-turbo-%{version}

%build
%cmake -DWITH_JPEG8=1 -DCMAKE_SKIP_INSTALL_RPATH:BOOL=ON -DENABLE_STATIC:BOOL=NO
%cmake_build

%install
%cmake_install
rm -f %{buildroot}%{_docdir}/%{name}/LICENSE.md
rm -f %{buildroot}%{_docdir}/%{name}/README.ijg

%check
%ctest --parallel 1

%files
%license LICENSE.md README.ijg
%doc %{_docdir}/%{name}/
%{_libdir}/libjpeg.so.*
%{_libdir}/libturbojpeg.so.*

%files devel
%{_includedir}/*.h
%{_libdir}/libjpeg.so
%{_libdir}/libturbojpeg.so
%{_libdir}/pkgconfig/libjpeg.pc
%{_libdir}/pkgconfig/libturbojpeg.pc
%{_libdir}/cmake/libjpeg-turbo/

%files utils
%{_bindir}/cjpeg
%{_bindir}/djpeg
%{_bindir}/jpegtran
%{_bindir}/rdjpgcom
%{_bindir}/wrjpgcom
%{_bindir}/tjbench
%{_mandir}/man1/*

%changelog
%autochangelog
