# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash fa4ff783f41c8fa08a58d32f094d7acc6c5ac268e23354bd49a40a35617463d6
%global debug_package %{nil}

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-workspace-wallpapers
Version:        6.8.3
Release:        1%{?dist}
Summary:        Wallpapers for the Plasma workspace
License:        LGPL-3.0-only AND CC-BY-SA-4.0
URL:            https://invent.kde.org/plasma/plasma-workspace-wallpapers
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires: qt6-qtbase-devel

%description
Default wallpapers for the Plasma workspace.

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

%oreon_files
%license LICENSES/*
%doc README.md

%changelog
%autochangelog
