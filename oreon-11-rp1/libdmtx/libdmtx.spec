# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2394bf1d1d693a5a4ca3cfcc1bb28a4d878bdb831ea9ca8f3d5c995d274bdc39

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libdmtx
Version:        0.7.8
Release:        1%{?dist}
Summary:        Library for reading and writing Data Matrix barcodes
License:        BSD-2-Clause
URL:            https://github.com/dmtx/libdmtx
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  flex
BuildRequires:  pkgconf
BuildRequires:  make

%description
libdmtx is an open source software library for reading and writing
Data Matrix 2D barcodes.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(libdmtx) = %{version}

%description devel
Headers and the pkg-config file for libdmtx.

%prep
%oreon_sha256
%autosetup -p1

%build
autoreconf -fi
%configure --disable-static
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete

%check
%make_build check

%ldconfig_scriptlets

%files
%license LICENSE
%doc README NEWS AUTHORS
%{_libdir}/libdmtx.so.0*

%files devel
%{_includedir}/dmtx.h
%{_libdir}/libdmtx.so
%{_libdir}/pkgconfig/libdmtx.pc
%{_mandir}/man3/libdmtx.3*

%changelog
%autochangelog
