# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4c50c448622dc9c5041ed10da7d87b3e4e71ccb49d4831a849211d423c5f5d33

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libqaccessibilityclient
Version:        0.6.0
Release:        1%{?dist}
Summary:        Accessibility helper library
License:        LGPL-2.1-only OR LGPL-3.0-only
URL:            https://invent.kde.org/libraries/libqaccessibilityclient
Source0:        https://download.kde.org/stable/libqaccessibilityclient/libqaccessibilityclient-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  qt6-qtbase-devel

%description
A library that helps Qt applications interact with accessibility services.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtbase-devel
Provides:       cmake(QAccessibilityClient) = %{version}

%description devel
Headers and CMake config files for libqaccessibilityclient.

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

%check
export QT_QPA_PLATFORM=offscreen
%ctest

%ldconfig_scriptlets

%files
%license LICENSES/*
%doc README.md
%{_libdir}/libqaccessibilityclient-qt6.so.*

%files devel
%{_includedir}/qaccessibilityclient/
%{_includedir}/QAccessibilityClient/
%{_libdir}/libqaccessibilityclient-qt6.so
%{_libdir}/cmake/QAccessibilityClient/
%{_libdir}/cmake/QAccessibilityClient6/

%changelog
%autochangelog
