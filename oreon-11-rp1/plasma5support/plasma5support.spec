# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e97329a0b0d200df15ec30cbf14c8572c72869eef65629a96e8cb3706361d105

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma5support
Version:        6.8.3
Release:        1%{?dist}
Summary:        Support components for porting from KF5 to KF6
License:        LGPL-2.0-or-later
URL:            https://invent.kde.org/plasma/plasma5support
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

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

%find_lang %{name} --all-name --with-qt

%check
export QT_QPA_PLATFORM=offscreen
%ctest

%ldconfig_scriptlets

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_libdir}/libPlasma5Support.so.*
%{_qt6_archdatadir}/qml/org/kde/plasma5support/
%{_datadir}/plasma5support/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/Plasma5Support/
%{_libdir}/libPlasma5Support.so
%{_libdir}/cmake/Plasma5Support/

%changelog
%autochangelog
