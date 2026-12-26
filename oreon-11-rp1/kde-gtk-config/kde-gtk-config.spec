# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 99a6068dded808cf3daccdb2204086ede978024b6083c465f123100f2858260c

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kde-gtk-config
Version:        6.8.4
Release:        1%{?dist}
Summary:        GTK settings synchronization for Plasma
License:        GPL-2.0-only OR GPL-3.0-only
URL:            https://invent.kde.org/plasma/kde-gtk-config
Source0:        https://download.kde.org/stable/plasma/6.8.4/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  gsettings-desktop-schemas-devel
BuildRequires:  gtk3-devel
BuildRequires:  kcolorscheme-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kdecoration-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  sassc

%description
Synchronizes KDE settings with GTK applications.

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
