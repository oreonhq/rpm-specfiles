# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b2be9d84fb6035d79c642c1f6b8196d3f04e673ea61e11deea8bf04213b0fe87

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           modemmanager-qt
Version:        6.32.0
Release:        1%{?dist}
Summary:        Qt wrapper for ModemManager
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/modemmanager-qt
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(mm-glib)
BuildRequires:  qt6-qttools-devel
Requires:       ModemManager

%description
ModemManagerQt is a Qt wrapper for the ModemManager D-Bus API.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6ModemManagerQt) = %{version}
Requires:       pkgconfig(mm-glib)

%description devel
Headers and CMake config files for modemmanager-qt.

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
%{_libdir}/libKF6ModemManagerQt.so.6*
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6ModemManagerQt/

%changelog
%autochangelog
