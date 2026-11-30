# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 53f9705366f1e142e921f3ec314d673d51341bd20d358c33ebe8fe4218d2cd6b

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           bluez-qt
Version:        6.32.0
Release:        1%{?dist}
Summary:        Qt wrapper for BlueZ
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/bluez-qt
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel
Requires:       bluez

%description
BluezQt is a Qt wrapper for BlueZ, the Linux Bluetooth stack, including QML bindings.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6BluezQt) = %{version}

%description devel
Headers and CMake config files for bluez-qt.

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
%ctest

%ldconfig_scriptlets

%files
%license LICENSES/*
%doc README.md
%{_libdir}/libKF6BluezQt.so.6*
%{_qt6_archdatadir}/qml/org/kde/bluezqt/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6BluezQt/

%changelog
%autochangelog
