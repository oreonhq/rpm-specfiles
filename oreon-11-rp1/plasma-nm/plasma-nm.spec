# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 74111ea898fa1fc5f72c895f22a261d1c8c2a4990ba6b4991be7458258570ced

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-nm
Version:        6.8.4
Release:        1%{?dist}
Summary:        Plasma NetworkManager integration
License:        GPL-2.0-or-later AND LGPL-2.0-or-later
URL:            https://invent.kde.org/plasma/plasma-nm
Source0:        https://download.kde.org/stable/plasma/6.8.4/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kcmutils-devel
BuildRequires:  kcolorscheme-devel
BuildRequires:  kcompletion-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  kirigami-addons-devel
BuildRequires:  kirigami-devel
BuildRequires:  knotifications-devel
BuildRequires:  kquickcharts-devel
BuildRequires:  ksvg-devel
BuildRequires:  kwallet-devel
BuildRequires:  libplasma-devel
BuildRequires:  modemmanager-qt-devel
BuildRequires:  networkmanager-qt-devel
BuildRequires:  openssl-devel
BuildRequires:  prison-devel
BuildRequires:  qca-devel
BuildRequires:  qcoro-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtwebengine-devel
BuildRequires:  qtkeychain-devel
Requires:       prison

%description
NetworkManager integration for the Plasma desktop, including VPN plugins.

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
%ctest -E "(kcm_.*_smoketest|mobileproviderstest)"

%oreon_files
%license LICENSES/*
%doc README.md

%changelog
%autochangelog
