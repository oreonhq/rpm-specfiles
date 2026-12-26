# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3b5b8f8e2812bfb8144fcb4fc00a4180b24586760e8d58b619a9daf3a4bbb594

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-activities-stats
Version:        6.8.4
Release:        1%{?dist}
Summary:        Library to access KDE activity manager statistics
License:        LGPL-2.1-only OR LGPL-3.0-only
URL:            https://invent.kde.org/plasma/plasma-activities-stats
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
BuildRequires:  plasma-activities-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires: dbus-daemon
BuildRequires: kactivitymanagerd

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
%oreon_autosplit

%check
export QT_QPA_PLATFORM=offscreen
dbus-run-session -- ctest --test-dir %{__cmake_builddir} --output-on-failure --force-new-ctest-process %{?_smp_mflags}

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*
%doc README.md

%oreon_files devel

%changelog
%autochangelog
