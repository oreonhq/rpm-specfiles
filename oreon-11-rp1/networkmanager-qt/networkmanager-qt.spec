# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 028134ebcb8aba0394377775a15741c8dc3fc33af9651508a6d819ac1e7f31a0

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           networkmanager-qt
Version:        6.32.0
Release:        1%{?dist}
Summary:        Qt wrapper for NetworkManager
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/networkmanager-qt
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(libnm)
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel
Requires:       NetworkManager

%description
NetworkManagerQt is a Qt wrapper for the NetworkManager D-Bus API, including QML bindings.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6NetworkManagerQt) = %{version}
Requires:       pkgconfig(libnm)

%description devel
Headers and CMake config files for networkmanager-qt.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install

%check
%ctest

%ldconfig_scriptlets

%files
%license LICENSES/*
%doc README.md
%{_libdir}/libKF6NetworkManagerQt.so.6*
%{_qt6_archdatadir}/qml/org/kde/networkmanager/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6NetworkManagerQt/

%changelog
%autochangelog
