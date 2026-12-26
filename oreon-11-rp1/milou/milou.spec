# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 92234f562f60a3020689ed23304efd9946fa0e44de5606c83051b5f5b76e0f17

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           milou
Version:        6.8.4
Release:        1%{?dist}
Summary:        Dedicated search application for Plasma
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://invent.kde.org/plasma/milou
Source0:        https://download.kde.org/stable/plasma/6.8.4/%{name}-%{version}.tar.xz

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
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel

%description
A dedicated search application built on KRunner.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install
%oreon_autosplit


%check
export QT_QPA_PLATFORM=offscreen
%ctest

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*


%changelog
%autochangelog
