# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 607b7cb63730a97d447454b17713b73ba7d237aa033b5580e247cc753dbf35e1

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           purpose
Version:        6.32.0
Release:        1%{?dist}
Summary:        KDE purpose-specific integrations
License:        LGPL-2.1-or-later AND LGPL-2.0-or-later AND GPL-2.0-or-later AND CC0-1.0
URL:            https://invent.kde.org/frameworks/purpose
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  intltool
BuildRequires:  kaccounts-integration-devel
BuildRequires:  kcmutils-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kdeclarative-devel
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  kirigami-devel
BuildRequires:  kitemmodels-devel
BuildRequires:  knotifications-devel
BuildRequires:  kservice-devel
BuildRequires:  prison-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

Requires:       accounts-qml-module
Requires:       kcmutils
Requires:       kitemmodels

%description
Framework for offering purpose-specific actions such as share, save, or send.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6Purpose) = %{version}

%description devel
Headers and CMake config files for purpose.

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
%{_libexecdir}/kf6/purposeprocess
%{_libdir}/libKF6Purpose*.so.*
%{_libdir}/qt6/plugins/kf6/purpose/
%{_libdir}/qt6/plugins/kf6/kfileitemaction/
%{_qt6_archdatadir}/qml/org/kde/purpose/
%{_datadir}/accounts/
%{_datadir}/qlogging-categories6/
%{_datadir}/icons/hicolor/
%{_datadir}/kf6/purpose/

%files devel
%{_includedir}/KF6/Purpose/
%{_includedir}/KF6/PurposeWidgets/
%{_libdir}/libKF6Purpose*.so
%{_libdir}/cmake/KF6Purpose/

%changelog
%autochangelog
