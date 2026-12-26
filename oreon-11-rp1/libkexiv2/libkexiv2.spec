# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 538b1c48faa05aa0c2d5775c95e39399963f7f76e4109396302aa49ef9414b95

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libkexiv2
Version:        26.12.0
Release:        1%{?dist}
Summary:        KDE wrapper around exiv2
License:        GPL-2.0-or-later
URL:            https://invent.kde.org/graphics/libkexiv2
Source0:        https://download.kde.org/stable/release-service/26.12.0/src/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  exiv2-devel
BuildRequires:  qt6-qtbase-devel

%description
A Qt library wrapping libexiv2 for reading and writing image metadata.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       exiv2-devel
Requires:       qt6-qtbase-devel
Provides:       cmake(KExiv2) = %{version}
Provides:       cmake(KExiv2Qt6) = %{version}

%description devel
Headers and CMake config files for libkexiv2.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON \
  -DQT_MAJOR_VERSION=6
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
