# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 85004fe6883270e3ed319c64671f81f5cb96d6adee6b7ef94f9f5e528ad03a1b

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma5support
Version:        6.8.4
Release:        1%{?dist}
Summary:        Support components for porting from KF5 to KF6
License:        LGPL-2.0-or-later
URL:            https://invent.kde.org/plasma/plasma5support
Source0:        https://download.kde.org/stable/plasma/6.8.4/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  kholidays-devel
BuildRequires:  ki18n-devel
BuildRequires:  kidletime-devel
BuildRequires:  kio-devel
BuildRequires:  knotifications-devel
BuildRequires:  kservice-devel
BuildRequires:  kunitconversion-devel
BuildRequires:  libksysguard-devel
BuildRequires:  networkmanager-qt-devel
BuildRequires:  plasma-activities-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  solid-devel

%description
Support components used when porting from Qt5/KF5 to Qt6/KF6.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kcoreaddons-devel
Requires:       kservice-devel
Provides:       cmake(Plasma5Support) = %{version}

%description devel
Headers and CMake config files for plasma5support.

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
%ctest -E "pluginloadertest"

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*
%doc README.md

%oreon_files devel

%changelog
%autochangelog
