# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 473395787e6921d37298e191cc1718f8818f630b98bdf312583ad25606f6a09e

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kcmutils
Version:        6.32.0
Release:        1%{?dist}
Summary:        Utilities for KDE System Settings modules
License:        LGPL-2.1-only AND LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/kcmutils
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kconfig-devel
BuildRequires:  kconfigwidgets-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  kxmlgui-devel
BuildRequires:  plasma-activities-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

%description
KDE Frameworks utilities for writing and loading System Settings modules.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kconfigwidgets-devel
Requires:       kio-devel
Requires:       plasma-activities-devel
Provides:       cmake(KF6KCMUtils) = %{version}
Provides:       cmake(KF6KCMUtilsQuick) = %{version}
Provides:       cmake(KF6KCMUtilsCore) = %{version}

%description devel
Headers and CMake config files for kcmutils.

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
%{_libdir}/libKF6KCMUtils.so.6*
%{_libdir}/libKF6KCMUtilsCore.so.6*
%{_libdir}/libKF6KCMUtilsQuick.so.6*
%{_qt6_archdatadir}/qml/org/kde/kcmutils/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6KCMUtils/
%{_libdir}/cmake/KF6KCMUtilsQuick/
%{_libdir}/cmake/KF6KCMUtilsCore/

%changelog
%autochangelog
