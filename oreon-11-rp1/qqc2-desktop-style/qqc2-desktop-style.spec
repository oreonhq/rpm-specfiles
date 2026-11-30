# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 57269c662c25d0ccea96e128a54bc57c3abe0b6b97ef586ea1195c147afc3a38

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           qqc2-desktop-style
Version:        6.32.0
Release:        1%{?dist}
Summary:        Style for Qt Quick Controls 2 that follows the KDE desktop theme
License:        LGPL-3.0-only AND (GPL-2.0-only OR GPL-3.0-only)
URL:            https://invent.kde.org/frameworks/qqc2-desktop-style
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  kcolorscheme-devel
BuildRequires:  kconfig-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kirigami-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

%description
A Qt Quick Controls 2 style that follows the active KDE desktop theme.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kcoreaddons-devel
Provides:       cmake(KF6QQC2DesktopStyle) = %{version}

%description devel
Headers and CMake config files for qqc2-desktop-style.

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
%{_qt6_archdatadir}/qml/org/kde/desktop/
%{_qt6_archdatadir}/qml/QtQuick/Controls/org.kde.desktop/
%{_libdir}/qt6/plugins/kf6/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/cmake/KF6QQC2DesktopStyle/

%changelog
%autochangelog
