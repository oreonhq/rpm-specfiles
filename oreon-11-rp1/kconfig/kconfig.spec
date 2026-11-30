# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5ec91eeb6b02db8a8c2e31e3ffdd85165bfa815729a45ca11922369098fd3fcf

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kconfig
Version:        6.32.0
Release:        1%{?dist}
Summary:        KDE Frameworks configuration system
License:        LGPL-2.0-or-later AND LGPL-2.0-only AND LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/kconfig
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
KConfig provides an advanced configuration system for KDE applications, including command-line tools and QML bindings.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6Config) = %{version}

%description devel
Headers and CMake config files for kconfig.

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
%ctest

%ldconfig_scriptlets

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_libdir}/libKF6ConfigCore.so.6*
%{_libdir}/libKF6ConfigGui.so.6*
%{_libdir}/libKF6ConfigQml.so.6*
%{_bindir}/kreadconfig6
%{_bindir}/kwriteconfig6
%{_libexecdir}/kf6/kconf_update
%{_libexecdir}/kf6/kconfig_compiler_kf6
%{_qt6_archdatadir}/qml/org/kde/config/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6Config/

%changelog
%autochangelog
