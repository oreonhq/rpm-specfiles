# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 874e13434e808cb0b2081af0f993e09236d0c3e44a6ae37d4fe724ee7547a912

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           frameworkintegration
Version:        6.32.0
Release:        1%{?dist}
Summary:        Integration of Qt applications with KDE workspaces
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/frameworkintegration
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kcolorscheme-devel
BuildRequires:  kconfig-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  knewstuff-devel
BuildRequires:  knotifications-devel
BuildRequires:  kpackage-devel
BuildRequires:  kwidgetsaddons-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

%description
KDE Frameworks components that integrate Qt applications with KDE workspaces.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kcolorscheme-devel
Requires:       kiconthemes-devel
Requires:       kwidgetsaddons-devel
Provides:       cmake(KF6FrameworkIntegration) = %{version}

%description devel
Headers and CMake config files for frameworkintegration.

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
%{_libdir}/libKF6Style.so.6*
%{_libexecdir}/kf6/
%{_libdir}/qt6/plugins/
%{_datadir}/qlogging-categories6/
%{_datadir}/knotifications6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6FrameworkIntegration/

%changelog
%autochangelog
