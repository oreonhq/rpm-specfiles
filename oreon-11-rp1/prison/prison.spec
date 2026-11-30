# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 13d904f7514ffe32e49fe09a2b5e10125f825d42c26ee52294c15ce1bfab3970

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           prison
Version:        6.32.0
Release:        1%{?dist}
Summary:        Barcode API providing QR, Data Matrix and similar codes
License:        MIT
URL:            https://invent.kde.org/frameworks/prison
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(libdmtx)
BuildRequires:  pkgconfig(libqrencode)
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtmultimedia-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  cmake(ZXing)

%description
Prison is a barcode abstraction API providing QR codes, Data Matrix, and related formats, including a scanner module and QML bindings.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6Prison) = %{version}
Provides:       cmake(KF6PrisonScanner) = %{version}

%description devel
Headers and CMake config files for prison.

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
%{_libdir}/libKF6Prison.so.6*
%{_libdir}/libKF6PrisonScanner.so.6*
%{_qt6_archdatadir}/qml/org/kde/prison/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6Prison/
%{_libdir}/cmake/KF6PrisonScanner/

%changelog
%autochangelog
