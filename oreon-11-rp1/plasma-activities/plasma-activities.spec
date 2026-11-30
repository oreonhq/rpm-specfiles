# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash bdd3c491e74a2c4b1afa3c8074edfbf8b024b6584c945e56ed9f3a28254c80f1

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-activities
Version:        6.8.3
Release:        1%{?dist}
Summary:        Core components for the KDE Activity Manager
License:        GPL-2.0-or-later AND LGPL-2.1-or-later AND (LGPL-2.1-only OR LGPL-3.0-only)
URL:            https://invent.kde.org/plasma/plasma-activities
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
BuildRequires:  kwindowsystem-devel
BuildRequires:  qt6-qtdeclarative-devel

%description
Core library and QML bindings for KDE Plasma activities.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtdeclarative-devel
Provides:       cmake(PlasmaActivities) = %{version}

%description devel
Headers and CMake config files for plasma-activities.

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
%{_bindir}/plasma-activities-cli6
%{_libdir}/libPlasmaActivities.so.*
%{_qt6_archdatadir}/qml/org/kde/activities/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/PlasmaActivities/
%{_includedir}/plasma/activities/
%{_libdir}/libPlasmaActivities.so
%{_libdir}/cmake/PlasmaActivities/

%changelog
%autochangelog
