# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1d47a61f9f397f212d7a23d7ed7a7289b026757a050610304bb945dc067937e2

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           breeze
Version:        6.8.3
Release:        1%{?dist}
Summary:        Breeze visual style for the Plasma desktop
License:        GPL-2.0-or-later
URL:            https://invent.kde.org/plasma/breeze
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  frameworkintegration-devel
BuildRequires:  kcmutils-devel
BuildRequires:  kcolorscheme-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kdecoration-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kirigami-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtsvg-devel

%description
The default Breeze visual style for the KDE Plasma desktop.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(Breeze) = %{version}

%description devel
Headers and CMake config files for breeze.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON \
  -DBUILD_QT5=OFF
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
