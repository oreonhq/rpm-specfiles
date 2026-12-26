# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 42a806cf7c70a0c8c205d9a77664596f554c4003027a2718d2939057b51198a0

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kinfocenter
Version:        6.8.4
Release:        1%{?dist}
Summary:        Utility providing information about your system
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://invent.kde.org/plasma/kinfocenter
Source0:        https://download.kde.org/stable/plasma/6.8.4/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kauth-devel
BuildRequires:  kcmutils-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kdoctools-devel
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  kirigami-devel
BuildRequires:  kirigami-addons-devel
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  libusb1-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtgraphs-devel
Requires:       kdeclarative
Requires:       qt6-qtgraphs
Requires:       systemsettings

%description
A utility that shows information about the computer hardware and software.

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
%doc README.md

%changelog
%autochangelog
