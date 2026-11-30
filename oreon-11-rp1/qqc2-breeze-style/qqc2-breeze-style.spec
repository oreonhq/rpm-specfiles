# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 73501d76471781d1205c6f8e094cadbe9d65443de34246a218a1a802771a9d45

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           qqc2-breeze-style
Version:        6.8.3
Release:        1%{?dist}
Summary:        Breeze-inspired style for Qt Quick Controls 2
License:        LGPL-2.0-or-later
URL:            https://invent.kde.org/plasma/qqc2-breeze-style
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  kcolorscheme-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kirigami-devel
BuildRequires:  kquickcharts-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

%description
A Qt Quick Controls 2 style inspired by Breeze for KDE Plasma.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(QQC2BreezeStyle) = %{version}

%description devel
CMake config files for qqc2-breeze-style.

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

%files
%license LICENSES/*
%doc README.md
%{_qt6_archdatadir}/qml/org/kde/breeze/
%{_qt6_archdatadir}/qml/QtQuick/Controls/org.kde.breeze/
%{_libdir}/qt6/plugins/kf6/
%{_datadir}/color-schemes/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/QQC2BreezeStyle/
%{_libdir}/cmake/QQC2BreezeStyle/

%changelog
%autochangelog
