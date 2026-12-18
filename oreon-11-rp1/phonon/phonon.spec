# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3287ffe0fbcc2d4aa1363f9e15747302d0b080090fe76e5f211d809ecb43f39a

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           phonon
Version:        4.12.0
Release:        1%{?dist}
Summary:        Multimedia abstraction layer
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/libraries/phonon
Source0:        https://download.kde.org/stable/phonon/%{version}/phonon-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  pulseaudio-libs-devel
BuildRequires:  qt6-qt5compat-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qttools-devel

%description
A multimedia abstraction library used by KDE applications, built for Qt 6.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtbase-devel
Provides:       cmake(Phonon4Qt6) = %{version}
Provides:       cmake(Phonon4Qt6Experimental) = %{version}

%description devel
Headers and CMake config files for phonon.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON \
  -DPHONON_BUILD_QT5=OFF
%cmake_build

%install
%cmake_install
%oreon_autosplit

%check
export QT_QPA_PLATFORM=offscreen
%ctest

%ldconfig_scriptlets

%oreon_files
%license COPYING.LIB COPYING

%oreon_files devel

%changelog
%autochangelog
