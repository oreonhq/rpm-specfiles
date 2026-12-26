# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 49ae80af2ff660e9da764eae66c86e6bea6aab174da3951d1956d13735e97d69
%global debug_package %{nil}

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-workspace-wallpapers
Version:        6.8.4
Release:        1%{?dist}
Summary:        Wallpapers for the Plasma workspace
License:        LGPL-3.0-only AND CC-BY-SA-4.0
URL:            https://invent.kde.org/plasma/plasma-workspace-wallpapers
Source0:        https://download.kde.org/stable/plasma/6.8.4/%{name}-%{version}.tar.xz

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
%doc README.md

%changelog
%autochangelog
