# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 60f8de14e4a6026c5e843355a180dadd038d6efe41eb9c9a2444971915466b41

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kdnssd
Version:        6.32.0
Release:        1%{?dist}
Summary:        Network service discovery using DNS-SD
License:        BSD-3-Clause AND LGPL-2.0-or-later
URL:            https://invent.kde.org/frameworks/kdnssd
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  pkgconfig(avahi-client)
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qttools-devel

%description
KDNSSD is a library for handling the DNS-based Service Discovery Protocol (DNS-SD), the Zeroconf specification, via Avahi.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6DNSSD) = %{version}

%description devel
Headers and CMake config files for kdnssd.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install

%find_lang %{name} --all-name --with-qt

%check
%ctest

%ldconfig_scriptlets

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_libdir}/libKF6DNSSD.so.6*
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6DNSSD/

%changelog
%autochangelog
