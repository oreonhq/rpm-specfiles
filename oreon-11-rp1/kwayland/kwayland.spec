# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 00090254b86f1774e296b4dc7d69d073ee08efb75419c9b5d0955eeae0378a56

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kwayland
Version:        6.8.3
Release:        1%{?dist}
Summary:        Qt-style wrapper for the Wayland libraries
License:        LGPL-2.1-only OR LGPL-3.0-only
URL:            https://invent.kde.org/frameworks/kwayland
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  plasma-wayland-protocols
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  wayland-protocols

%description
A Qt-style client and server wrapper around the Wayland libraries.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtbase-devel
Requires:       qt6-qtwayland-devel
Provides:       cmake(KWayland) = %{version}

%description devel
Headers and CMake config files for kwayland.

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
export QT_QPA_PLATFORM=offscreen
%ctest

%ldconfig_scriptlets

%files
%license LICENSES/*
%doc README.md
%{_libdir}/libKWaylandClient.so.*
%{_libdir}/libKWayland.so.*
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KWayland/
%{_includedir}/kwayland/
%{_libdir}/libKWaylandClient.so
%{_libdir}/libKWayland.so
%{_libdir}/cmake/KWayland/

%changelog
%autochangelog
