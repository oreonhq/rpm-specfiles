# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6d91de8d57fdbbc52848aeda4338a5f7b1cd08b674e586dd42b28cf4952fd526

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           aurorae
Version:        6.8.4
Release:        1%{?dist}
Summary:        Themeable window decoration for KWin
License:        GPL-2.0-or-later
URL:            https://invent.kde.org/plasma/aurorae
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
BuildRequires:  kcoreaddons-devel
BuildRequires:  kdecoration-devel
BuildRequires:  ki18n-devel
BuildRequires:  knewstuff-devel
BuildRequires:  kpackage-devel
BuildRequires:  ksvg-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

%description
Themeable window decorations for KWin.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(Aurorae) = %{version}

%description devel
Headers and CMake config files for aurorae.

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
%doc README

%oreon_files devel

%changelog
%autochangelog
