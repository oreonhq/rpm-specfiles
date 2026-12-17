# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 305f4e2b82eb073be6ac3e50ace85578b3c0c409be262ccc51d445449e3d9312
%global debug_package %{nil}

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           extra-cmake-modules
Version:        6.32.0
Release:        1%{?dist}
Summary:        Extra CMake modules and scripts for KDE
License:        BSD-2-Clause AND BSD-3-Clause AND MIT AND CC0-1.0
URL:            https://invent.kde.org/frameworks/extra-cmake-modules
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz
Patch0:         dc2bc9b098ded38d12a9b8e30df575de6e070095.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  doxygen
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  qt6-qtdeclarative-devel

Requires:       cmake

%description
Extra CMake Modules provides additional CMake modules used by KDE software
and other CMake-based projects, including find modules, KDE build settings,
and toolchain files.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_cmake \
  -DBUILD_WITH_QT6=ON \
  -DBUILD_TESTING=ON
%oreon_cmake_build

%install
%oreon_cmake_install

%check
%oreon_ctest -E KDEFetchTranslations

%files
%license COPYING-CMAKE-SCRIPTS LICENSES/BSD-2-Clause.txt LICENSES/BSD-3-Clause.txt LICENSES/MIT.txt LICENSES/CC0-1.0.txt
%doc README.md
%{_datadir}/ECM/

%changelog
%autochangelog
