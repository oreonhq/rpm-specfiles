# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7b249cb02b867a6bf0b09b2ddea1e774e783b67770af5de7733aa2190e56a680

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kaccounts-integration
Version:        26.08.3
Release:        1%{?dist}
Summary:        KDE integration for Accounts-SSO and SignOn-SSO
License:        GPL-2.0-or-later
URL:            https://invent.kde.org/network/kaccounts-integration
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kcmutils-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  kwallet-devel
BuildRequires:  libaccounts-qt-devel
BuildRequires:  qcoro-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  signond-devel

Requires:       signon-kwallet-extension
Requires:       signon-plugin-oauth2
Requires:       signon-ui

%description
KDE integration for the Accounts-SSO and SignOn-SSO frameworks.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       libaccounts-qt-devel
Requires:       signond-devel
Requires:       intltool
Provides:       cmake(KAccounts6) = %{version}

%description devel
Headers and CMake config files for kaccounts-integration.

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
%{_libdir}/libkaccounts6.so.*
%{_qt6_archdatadir}/qml/org/kde/kaccounts/
%{_qt6_plugindir}/kaccounts/
%{_qt6_plugindir}/kf6/kded/
%{_qt6_plugindir}/plasma/kcms/
%{_datadir}/applications/kcm_kaccounts.desktop
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KAccounts6/
%{_libdir}/libkaccounts6.so
%{_libdir}/cmake/KAccounts6/

%changelog
%autochangelog
