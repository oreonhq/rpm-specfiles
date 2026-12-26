# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 95b6b1c64b0d4f4d0af56bffacf65477620d1320bc6ff2af8c41af93e71e5c01

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-activities
Version:        6.8.4
Release:        1%{?dist}
Summary:        Core components for the KDE Activity Manager
License:        GPL-2.0-or-later AND LGPL-2.1-or-later AND (LGPL-2.1-only OR LGPL-3.0-only)
URL:            https://invent.kde.org/plasma/plasma-activities
Source0:        https://download.kde.org/stable/plasma/6.8.4/%{name}-%{version}.tar.xz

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
%oreon_autosplit

%check
export QT_QPA_PLATFORM=offscreen
%ctest

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*
%doc README.md

%oreon_files devel

%changelog
%autochangelog
