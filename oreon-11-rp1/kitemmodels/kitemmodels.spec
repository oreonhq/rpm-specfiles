# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3a280dbdfc0733ffc9607897109b70b57af89c81dfca534ab92efb948eab3179

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kitemmodels
Version:        6.32.0
Release:        1%{?dist}
Summary:        Set of item models extending Qt model-view
License:        LGPL-2.0-only AND LGPL-2.0-or-later
URL:            https://invent.kde.org/frameworks/kitemmodels
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

%description
KItemModels provides a set of item models extending the Qt model-view framework, including QML bindings.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6ItemModels) = %{version}

%description devel
Headers and CMake config files for kitemmodels.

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
%{_libdir}/libKF6ItemModels.so.6*
%{_qt6_archdatadir}/qml/org/kde/kitemmodels/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6ItemModels/

%changelog
%autochangelog
