# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash bec64fd9f9098969b12136af44c0b9b3a983cfba10a5fd25a035b8e9a09c743b

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kaccounts-providers
Version:        26.08.3
Release:        1%{?dist}
Summary:        Online account providers for KDE accounts
License:        GPL-2.0-or-later AND GPL-3.0-or-later AND LGPL-2.0-or-later
URL:            https://invent.kde.org/network/kaccounts-providers
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz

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
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  kpackage-devel
BuildRequires:  libaccounts-qt-devel
BuildRequires:  qcoro-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtwebengine-devel
BuildRequires:  signond-devel

Requires:       kaccounts-integration
Requires:       signon-plugin-oauth2
Requires:       signon-ui
Requires:       qt6-qtwebengine

%description
KDE provider plugins for the Accounts-SSO and SignOn-SSO frameworks.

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

%files -f %{name}.lang
%license LICENSES/*
%{_qt6_plugindir}/kaccounts/ui/
%{_datadir}/accounts/
%config(noreplace) %{_sysconfdir}/signon-ui/webkit-options.d/
%{_datadir}/kpackage/
%{_datadir}/icons/hicolor/

%changelog
%autochangelog
