# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 46c9ebf7d5319a2bde9123427edb277b871740f4f79f65e79a382dde7e1891d9

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kstatusnotifieritem
Version:        6.32.0
Release:        1%{?dist}
Summary:        Implementation of Status Notifier Items
License:        LGPL-2.0-or-later
URL:            https://invent.kde.org/frameworks/kstatusnotifieritem
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  kwindowsystem-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  python3-devel
BuildRequires:  cmake(Shiboken6)
BuildRequires:  cmake(PySide6)

%description
KDE Frameworks implementation of the StatusNotifierItem specification.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6StatusNotifierItem) = %{version}

%description devel
Headers and CMake config files for kstatusnotifieritem.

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
%{_libdir}/libKF6StatusNotifierItem.so.6*
%{_datadir}/dbus-1/interfaces/*StatusNotifier*.xml
%{_datadir}/qlogging-categories6/

%{python3_sitearch}/KStatusNotifierItem*

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6StatusNotifierItem/

%changelog
%autochangelog
