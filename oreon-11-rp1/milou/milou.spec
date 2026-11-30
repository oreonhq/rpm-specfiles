# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 87706400f9f82277cba4aeffbcc8d67e74b89f33038a7d49c0e7db6db3138f86

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           milou
Version:        6.8.3
Release:        1%{?dist}
Summary:        Dedicated search application for Plasma
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://invent.kde.org/plasma/milou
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
BuildRequires:  ki18n-devel
BuildRequires:  krunner-devel
BuildRequires:  ksvg-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  libplasma-devel
BuildRequires:  qt6-qtdeclarative-devel

%description
A dedicated search application built on KRunner.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(Milou) = %{version}

%description devel
Headers and CMake config files for milou.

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
%{_libdir}/libmilou.so.*
%{_qt6_archdatadir}/qml/org/kde/milou/
%{_datadir}/plasma/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/milou/
%{_libdir}/libmilou.so
%{_libdir}/cmake/Milou/

%changelog
%autochangelog
