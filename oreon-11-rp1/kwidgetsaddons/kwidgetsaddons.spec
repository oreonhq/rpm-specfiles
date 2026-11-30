# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 53b2f5a65df51be4c15ed14c936aad480ab3e3425a4ea6ed95897ee48e173de9

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kwidgetsaddons
Version:        6.32.0
Release:        1%{?dist}
Summary:        Add-on widgets for Qt applications
License:        GPL-2.0-only AND LGPL-2.1-only AND Unicode-DFS-2016
URL:            https://invent.kde.org/frameworks/kwidgetsaddons
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qttools-devel

BuildRequires:  python3-devel
BuildRequires:  cmake(Shiboken6)
BuildRequires:  cmake(PySide6)

%description
A large set of desktop widgets for Qt Widget-based applications, plus a Qt Designer plugin.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6WidgetsAddons) = %{version}

%description devel
Headers and CMake config files for kwidgetsaddons.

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
%{_libdir}/libKF6WidgetsAddons.so.6*
%{_qt6_plugindir}/designer/
%{_datadir}/qlogging-categories6/

%{python3_sitearch}/KWidgetsAddons*

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6WidgetsAddons/

%changelog
%autochangelog
