# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 862137f40ac3daef29fb3cd83065373b70cb55aa42c3153a5b95aeaa4ac8daf7

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kdegraphics-mobipocket
Version:        26.12.0
Release:        1%{?dist}
Summary:        Library and tools for Mobipocket documents
License:        GPL-2.0-or-later
URL:            https://invent.kde.org/graphics/kdegraphics-mobipocket
Source0:        https://download.kde.org/stable/release-service/26.12.0/src/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kio-devel
BuildRequires:  qt6-qt5compat-devel
BuildRequires:  qt6-qtdeclarative-devel

%description
A library and tools for Mobipocket e-book files, used by KDE applications.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtbase-devel
Provides:       cmake(QMobipocket) = %{version}

%description devel
Headers and CMake config files for kdegraphics-mobipocket.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON \
  -DBUILD_WITH_QT6=ON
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

%oreon_files devel

%changelog
%autochangelog
