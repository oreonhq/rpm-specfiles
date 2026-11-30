# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e0fa8b3d951e85d1713e92f4d5c0622a5b0cd441a50383b8b26ac25cceab45c6

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kglobalacceld
Version:        6.8.3
Release:        1%{?dist}
Summary:        Daemon for global keyboard shortcuts
License:        LGPL-2.0-or-later
URL:            https://invent.kde.org/plasma/kglobalacceld
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kglobalaccel-devel
BuildRequires:  kio-devel
BuildRequires:  kservice-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel

%description
Background daemon implementing global keyboard shortcuts for Plasma.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KGlobalAccelD) = %{version}

%description devel
Headers and CMake config files for kglobalacceld.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install

%find_lang %{name} --all-name --with-qt

%check
export QT_QPA_PLATFORM=offscreen
%ctest

%ldconfig_scriptlets

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_bindir}/kglobalacceld
%{_libdir}/libKGlobalAccelD.so.*
%{_userunitdir}/
%{_datadir}/dbus-1/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KGlobalAccelD/
%{_libdir}/libKGlobalAccelD.so
%{_libdir}/cmake/KGlobalAccelD/

%changelog
%autochangelog
