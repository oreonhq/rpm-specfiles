# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4a18703f9957bf451d0729bfd5d58eef1fe9f09c79003f59201db6f8a249bd73

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           knighttime
Version:        6.8.4
Release:        1%{?dist}
Summary:        Helpers for scheduling the dark-light cycle
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/plasma/knighttime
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
BuildRequires:  kdbusaddons-devel
BuildRequires:  kholidays-devel
BuildRequires:  ki18n-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtpositioning-devel

%description
KDE helpers and a daemon for scheduling day and night color cycles.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtbase-devel
Provides:       cmake(KNightTime) = %{version}

%description devel
Headers and CMake config files for knighttime.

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
