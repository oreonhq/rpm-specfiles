# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 8f0e2157bb55aa36ac632c85bd4411bcbf2424c477cca3126b8b42ad33fa4fb8

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libkscreen
Version:        6.8.3
Release:        1%{?dist}
Summary:        KDE screen management library
License:        LGPL-2.1-or-later AND GPL-2.0-or-later AND (GPL-2.0-only OR GPL-3.0-only)
URL:            https://invent.kde.org/plasma/libkscreen
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  plasma-wayland-protocols-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires: dbus-x11
BuildRequires: hwdata
BuildRequires: xwayland-run
%description
A library for screen management in KDE Plasma, including a command-line doctor tool.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6Screen) = %{version}

%description devel
Headers and CMake config files for libkscreen.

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
xwfb-run -- ctest --test-dir %{__cmake_builddir} --output-on-failure --force-new-ctest-process -E "test(backendloader|qscreenbackend|inprocess)" -j1

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*
%doc README.md

%oreon_files devel

%changelog
%autochangelog
