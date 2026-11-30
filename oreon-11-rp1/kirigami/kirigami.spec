# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1cb13ef3ad1885726c383bcd1a35c494db3e9c2cf87b49398ea34d63129cf6d7

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kirigami
Version:        6.32.0
Release:        1%{?dist}
Summary:        QtQuick based UI component set
License:        LGPL-2.0-only
URL:            https://invent.kde.org/frameworks/kirigami
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  libomp-devel

%description
KDE Frameworks QtQuick component set for building convergent applications.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtdeclarative-devel
Requires:       libomp-devel
Provides:       cmake(KF6Kirigami) = %{version}
Provides:       cmake(KF6Kirigami2) = %{version}
Provides:       cmake(KF6KirigamiPlatform) = %{version}

%description devel
Headers and CMake config files for kirigami.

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
%{_libdir}/libKirigami*.so.6*
%{_qt6_archdatadir}/qml/org/kde/kirigami*
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKirigami*.so
%{_libdir}/cmake/KF6Kirigami/
%{_libdir}/cmake/KF6Kirigami2/
%{_libdir}/cmake/KF6KirigamiPlatform/

%changelog
%autochangelog
