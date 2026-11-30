# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 84dd9e0775ccff18eb751f6a86ea909bf9eb4a95596baef097684b6646e33764

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kdbusaddons
Version:        6.32.0
Release:        1%{?dist}
Summary:        Convenience classes for D-Bus
License:        LGPL-2.1-only OR LGPL-3.0-only
URL:            https://invent.kde.org/frameworks/kdbusaddons
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qttools-devel

%description
KDBusAddons provides convenience classes on top of Qt D-Bus, including the kquitapp6 utility.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6DBusAddons) = %{version}

%description devel
Headers and CMake config files for kdbusaddons.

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
%{_libdir}/libKF6DBusAddons.so.6*
%{_bindir}/kquitapp6
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6DBusAddons/

%changelog
%autochangelog
