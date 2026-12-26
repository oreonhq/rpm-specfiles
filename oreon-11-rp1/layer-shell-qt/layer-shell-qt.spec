# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 56a82dfa65ac139561bc27c68768746ba4ad521eb85112b3c41308bf301c9130

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           layer-shell-qt
Version:        6.8.4
Release:        1%{?dist}
Summary:        Qt 6 component exposing the Wayland layer-shell protocol
License:        GPL-2.0-or-later AND (GPL-2.0-only OR GPL-3.0-only)
URL:            https://invent.kde.org/plasma/layer-shell-qt
Source0:        https://download.kde.org/stable/plasma/6.8.4/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  pkgconfig(wayland-protocols)

%description
A Qt 6 library that exposes the Wayland wl-layer-shell protocol.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtbase-devel
Requires:       qt6-qtwayland-devel
Provides:       cmake(LayerShellQt) = %{version}

%description devel
Headers and CMake config files for layer-shell-qt.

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
