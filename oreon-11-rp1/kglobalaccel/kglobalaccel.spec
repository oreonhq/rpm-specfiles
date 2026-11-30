# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d5ad10eb041ef8f46074bb1df4cf3475888421d849bc667a7afc6c5bf8cc1640

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kglobalaccel
Version:        6.32.0
Release:        1%{?dist}
Summary:        Global desktop keyboard shortcuts
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/kglobalaccel
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

%description
KDE Frameworks library for registering global desktop keyboard shortcuts.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6GlobalAccel) = %{version}

%description devel
Headers and CMake config files for kglobalaccel.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install

%check
%ctest

%ldconfig_scriptlets

%files
%license LICENSES/*
%doc README.md
%{_libdir}/libKF6GlobalAccel.so.6*
%{_datadir}/dbus-1/interfaces/kf6_org.kde.KGlobalAccel*.xml
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6GlobalAccel/

%changelog
%autochangelog
