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
BuildRequires:  kirigami
BuildRequires:  kxmlgui-devel
BuildRequires:  plasma-activities-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel
Requires:       kirigami

%description
KDE Frameworks utilities for writing and loading System Settings modules.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kconfigwidgets-devel
Requires:       kio-devel
Requires:       plasma-activities-devel
Requires:       kcoreaddons-devel
Requires:       qt6-qtdeclarative-devel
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
%oreon_autosplit


%check
export QT_QPA_PLATFORM=offscreen
%ctest

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*
%doc README.md

%oreon_files devel

%changelog
%autochangelog
