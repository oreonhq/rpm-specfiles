# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a44aa32511a1ce842e8c6adac972f268d662d736650cff6c86360112c4dd2681

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libksysguard
Version:        6.8.3
Release:        1%{?dist}
Summary:        KDE system monitor library
License:        LGPL-2.1-or-later AND (GPL-2.0-only OR GPL-3.0-only)
URL:            https://invent.kde.org/plasma/libksysguard
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kauth-devel
BuildRequires:  kconfig-devel
BuildRequires:  kconfigwidgets-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kglobalaccel-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kio-devel
BuildRequires:  kjobwidgets-devel
BuildRequires:  knewstuff-devel
BuildRequires:  kpackage-devel
BuildRequires:  kservice-devel
BuildRequires:  kwidgetsaddons-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  libcap-devel
BuildRequires:  libnl3-devel
BuildRequires:  libpcap-devel
BuildRequires:  lm_sensors-devel
BuildRequires:  qt6-qtdeclarative-devel

%description
Libraries for KDE system monitoring tools.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KSysGuard) = %{version}
Provides:       cmake(KSysGuardFormatter) = %{version}
Provides:       cmake(KSysGuardSensorFaces) = %{version}
Provides:       cmake(KSysGuardSensors) = %{version}
Provides:       cmake(KSysGuardSystemStats) = %{version}

%description devel
Headers and CMake config files for libksysguard.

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
%{_libdir}/libKSysGuard*.so.*
%{_libdir}/libksysguardformatter.so.*
%{_libdir}/liblsofui.so.*
%{_libdir}/libprocesscore.so.*
%{_libdir}/libprocessui.so.*
%{_qt6_archdatadir}/qml/org/kde/ksysguard/
%{_datadir}/ksysguard/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KSysGuard/
%{_includedir}/ksysguard/
%{_libdir}/libKSysGuard*.so
%{_libdir}/libksysguardformatter.so
%{_libdir}/liblsofui.so
%{_libdir}/libprocesscore.so
%{_libdir}/libprocessui.so
%{_libdir}/cmake/KSysGuard*/

%changelog
%autochangelog
