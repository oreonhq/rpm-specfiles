# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ea1bf879d181e498d1786451234a0e58827f35cfb4c667661412cd551741e81a

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kguiaddons
Version:        6.32.0
Release:        1%{?dist}
Summary:        Utilities for graphical user interfaces
License:        LGPL-2.1-only OR LGPL-3.0-only
URL:            https://invent.kde.org/frameworks/kguiaddons
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  cmake(PlasmaWaylandProtocols)
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcb)

BuildRequires:  python3-devel
BuildRequires:  cmake(Shiboken6)
BuildRequires:  cmake(PySide6)

%description
KGuiAddons provides utilities for graphical user interfaces, including Wayland and X11 helpers, a geo URI handler, and QML bindings.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6GuiAddons) = %{version}

%description devel
Headers and CMake config files for kguiaddons.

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
%{_libdir}/libKF6GuiAddons.so.6*
%{_bindir}/kde-geo-uri-handler
%{_datadir}/applications/*geo-handler.desktop
%{_qt6_archdatadir}/qml/org/kde/guiaddons/
%{_datadir}/qlogging-categories6/

%{python3_sitearch}/KGuiAddons*

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6GuiAddons/

%changelog
%autochangelog
