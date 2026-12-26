# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b8280a06b5fafb39da52cfb758df7f71ff027ed07f8a80701e39c7c0729f854d

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kaccounts-providers
Version:        26.12.0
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
%oreon_filelist


%check
export QT_QPA_PLATFORM=offscreen
%ctest

%oreon_files
%license LICENSES/*

%changelog
%autochangelog
