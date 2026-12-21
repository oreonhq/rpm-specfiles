# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 19eacf5ce55d7fe6a990a45142589cdf7da0c7b68701797f133482cb44f189fa

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           librevenge
Version:        0.0.6
Release:        1%{?dist}
Summary:        Library for reverse-engineered document format filters
License:        MPL-2.0
URL:            https://sourceforge.net/p/libwpd/librevenge
Source0:        https://downloads.sourceforge.net/libwpd/librevenge-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  boost-devel
BuildRequires:  pkgconfig(zlib)
BuildRequires:  cppunit-devel
BuildRequires:  make

%description
A base library for filters that convert between document formats via a reverse-engineered API.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(librevenge-0.0) = %{version}
Provides:       pkgconfig(librevenge-stream-0.0) = %{version}
Provides:       pkgconfig(librevenge-generators-0.0) = %{version}

%description devel
Headers and pkg-config files for librevenge.

%prep
%oreon_sha256
%autosetup -p1

%build
autoreconf -fi
%configure --disable-static --disable-werror
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete

%check
%make_build check

%ldconfig_scriptlets

%files
%license COPYING.MPL COPYING.LGPL
%doc README NEWS
%{_libdir}/librevenge-0.0.so.0*
%{_libdir}/librevenge-stream-0.0.so.0*
%{_libdir}/librevenge-generators-0.0.so.0*

%files devel
%{_includedir}/librevenge-0.0/
%{_libdir}/librevenge-0.0.so
%{_libdir}/librevenge-stream-0.0.so
%{_libdir}/librevenge-generators-0.0.so
%{_libdir}/pkgconfig/librevenge-0.0.pc
%{_libdir}/pkgconfig/librevenge-stream-0.0.pc
%{_libdir}/pkgconfig/librevenge-generators-0.0.pc

%changelog
%autochangelog
