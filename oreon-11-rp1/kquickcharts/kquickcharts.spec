# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9f676e504f73fa43e394833e514522baac3f3ca2b8c63908eef7f6bdf1053046

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kquickcharts
Version:        6.32.0
Release:        1%{?dist}
Summary:        QtQuick high-performance charts module
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/kquickcharts
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  spirv-tools
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

%description
KDE Frameworks Qt Quick module for high-performance charts.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtdeclarative-devel
Provides:       cmake(KF6QuickCharts) = %{version}

%description devel
Headers and CMake config files for kquickcharts.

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
export QT_QPA_PLATFORM=offscreen
%ctest

%ldconfig_scriptlets

%files
%license LICENSES/*
%doc README.md
%{_libdir}/libQuickCharts*.so*
%{_qt6_archdatadir}/qml/org/kde/quickcharts/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/cmake/KF6QuickCharts/

%changelog
%autochangelog
