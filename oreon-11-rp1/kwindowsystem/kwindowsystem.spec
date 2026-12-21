# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 43a32eb940c740f5acc917ce24c4939ba08b9e08c26091dbb5577ad0ef74f3a0

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kwindowsystem
Version:        6.32.0
Release:        1%{?dist}
Summary:        Access to the windowing system
License:        MIT AND (LGPL-2.1-only OR LGPL-3.0-only)
URL:            https://invent.kde.org/frameworks/kwindowsystem
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz
Patch0:         no-x11-tests.patch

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
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  cmake(PlasmaWaylandProtocols)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xrender)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-keysyms)
BuildRequires:  pkgconfig(xcb-icccm)
BuildRequires: pkgconfig(xfixes)
BuildRequires: xorg-server
BuildRequires: xwayland-run

%description
KWindowSystem provides information about and allows interaction with the windowing system, with X11 and Wayland backends.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6WindowSystem) = %{version}

%description devel
Headers and CMake config files for kwindowsystem.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install
%oreon_autosplit


%check
wlheadless-run -- ctest --test-dir %{__cmake_builddir} --output-on-failure --force-new-ctest-process -E "((thread|kwindowsystemx11|kwindowinfox11)test|netrootinfotestwm)" -j1

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*
%doc README.md

%oreon_files devel

%changelog
%autochangelog
