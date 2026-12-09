# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7d4cdf1e4332ebfee8085ad960075045e7763cb291b3ccf4744d7cbf08a22b75

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libsigc++2
Version:        2.12.2
Release:        2%{?dist}
Summary:        Type-safe callback system for C++, version 2.x
License:        LGPL-2.1-or-later
URL:            https://libsigcplusplus.github.io/libsigcplusplus
Source0:        https://github.com/libsigcplusplus/libsigcplusplus/releases/download/%{version}/libsigc++-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  gcc-c++
BuildRequires:  pkgconf

Provides:       libsigc++20 = %{version}-%{release}
Provides:       libsigc++20%{?_isa} = %{version}-%{release}

%description
libsigc++ implements a typesafe callback system for standard C++. It allows
you to define signals and to connect those signals to any callback function,
defined either as a global function or a member function. This package
provides the 2.x ABI used by cairomm and glibmm 2.4.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(sigc++-2.0) = %{version}

%description devel
Headers and the pkg-config file for libsigc++ 2.x.

%prep
%oreon_sha256
%autosetup -n libsigc++-%{version} -p1

%build
%meson -Dbuild-examples=false
%meson_build

%install
%meson_install

%check
%meson_test

%ldconfig_scriptlets

%files
%license COPYING
%doc README.md NEWS
%{_libdir}/libsigc-2.0.so.*

%files devel
%{_includedir}/sigc++-2.0/
%{_libdir}/sigc++-2.0/
%{_libdir}/libsigc-2.0.so
%{_libdir}/pkgconfig/sigc++-2.0.pc

%changelog
%autochangelog
