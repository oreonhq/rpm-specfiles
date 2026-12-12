# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ca3ecd13005309e0322bc64a26f2960e613f2a9a9cedee845865c2d042f73b3c

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           varlink
Version:        24.0.1
Release:        1%{?dist}
Summary:        C implementation of the varlink protocol
License:        Apache-2.0
URL:            https://github.com/varlink/libvarlink
Source0:        https://github.com/varlink/libvarlink/archive/refs/tags/v%{version}.tar.gz
Patch0:         https://github.com/varlink/libvarlink/commit/27e4f4504b3c60356b9507e926aae2b82ba47275.patch#/%{name}-const-strchr.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  pkgconf
BuildRequires:  bash

%description
A C implementation of the varlink protocol used by system services.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(libvarlink) = %{version}

%description devel
Headers and the pkg-config file for libvarlink.

%prep
%oreon_sha256
%autosetup -n libvarlink-%{version} -p1

%build
%meson
%meson_build

%install
%meson_install

%check
%meson_test

%ldconfig_scriptlets

%files
%license LICENSE
%doc README.md
%{_bindir}/
%{_libdir}/libvarlink.so.*
%{_mandir}/man1/*

%files devel
%{_includedir}/varlink.h
%{_libdir}/libvarlink.so
%{_libdir}/pkgconfig/libvarlink.pc

%changelog
%autochangelog
