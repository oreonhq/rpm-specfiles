# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 88681ff26460d3498b966aa3d16f4b9ba60e5571408af6341b46f6da35ec141f

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-activities-stats
Version:        6.8.3
Release:        1%{?dist}
Summary:        Library to access KDE activity manager statistics
License:        LGPL-2.1-only OR LGPL-3.0-only
URL:            https://invent.kde.org/plasma/plasma-activities-stats
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  boost-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  plasma-activities-devel
BuildRequires:  qt6-qtdeclarative-devel

%description
A library for accessing usage statistics collected by the KDE activity manager.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       plasma-activities-devel
Provides:       cmake(PlasmaActivitiesStats) = %{version}

%description devel
Headers and CMake config files for plasma-activities-stats.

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
%{_libdir}/libPlasmaActivitiesStats.so.*
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/PlasmaActivitiesStats/
%{_includedir}/plasmaactivitiesstats/
%{_libdir}/libPlasmaActivitiesStats.so
%{_libdir}/cmake/PlasmaActivitiesStats/

%changelog
%autochangelog
