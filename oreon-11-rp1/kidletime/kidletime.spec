# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a7b53ff5a5f80bf8b8869b377de11594c9e5bccf84064c96efd6bab16974c1be

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kidletime
Version:        6.32.0
Release:        1%{?dist}
Summary:        Monitoring user and system idle time
License:        LGPL-2.0-only
URL:            https://invent.kde.org/frameworks/kidletime
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(xscrnsaver)
BuildRequires:  cmake(PlasmaWaylandProtocols)
BuildRequires:  qt6-qttools-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(x11)

%description
KIdleTime reports the idle time of the user and system, with X11 and Wayland platform plugins.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6IdleTime) = %{version}

%description devel
Headers and CMake config files for kidletime.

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
%{_libdir}/libKF6IdleTime.so.6*
%{_qt6_plugindir}/kf6/org.kde.kidletime.platforms/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6IdleTime/

%changelog
%autochangelog
