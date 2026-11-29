# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 95d8e2cae530c546d9437459deb8a1bea38d572f0f9772cc2860dc143637f256

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           polkit-qt-1
Version:        0.201.1
Release:        1%{?dist}
Summary:        Qt bindings for PolicyKit
License:        LGPL-2.0-or-later AND BSD-3-Clause
URL:            https://invent.kde.org/libraries/polkit-qt-1
Source0:        https://download.kde.org/stable/polkit-qt-1/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconfig(polkit-gobject-1)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  qt6-qtbase-devel

%description
Polkit-qt-1 provides Qt bindings for PolicyKit, used by KDE applications
to authenticate privileged operations.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(PolkitQt6-1) = %{version}
Provides:       pkgconfig(polkit-qt6-1) = %{version}

%description devel
Headers, CMake config, and pkg-config files for polkit-qt-1.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DQT_MAJOR_VERSION=6 \
  -DBUILD_TEST=ON
%cmake_build

%install
%cmake_install

%check
%ctest

%ldconfig_scriptlets

%files
%license LICENSES/*
%doc README.md
%{_libdir}/libpolkit-qt6-core-1.so.1*
%{_libdir}/libpolkit-qt6-agent-1.so.1*
%{_libdir}/libpolkit-qt6-gui-1.so.1*

%files devel
%{_includedir}/polkit-qt6-1/
%{_libdir}/libpolkit-qt6-core-1.so
%{_libdir}/libpolkit-qt6-agent-1.so
%{_libdir}/libpolkit-qt6-gui-1.so
%{_libdir}/cmake/PolkitQt6-1/
%{_libdir}/pkgconfig/polkit-qt6-1.pc
%{_libdir}/pkgconfig/polkit-qt6-core-1.pc
%{_libdir}/pkgconfig/polkit-qt6-agent-1.pc
%{_libdir}/pkgconfig/polkit-qt6-gui-1.pc

%changelog
%autochangelog
