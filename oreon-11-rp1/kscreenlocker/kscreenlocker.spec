# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 03c61481bb8934c6beaf8f8dd986d2679c0f59f8336e548d85f0872b767edf01

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kscreenlocker
Version:        6.8.3
Release:        1%{?dist}
Summary:        Secure lock screen architecture for Plasma
License:        GPL-2.0-or-later AND (GPL-2.0-only OR GPL-3.0-only)
URL:            https://invent.kde.org/plasma/kscreenlocker
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kcmutils-devel
BuildRequires:  kcrash-devel
BuildRequires:  kglobalaccel-devel
BuildRequires:  ki18n-devel
BuildRequires:  kidletime-devel
BuildRequires:  kio-devel
BuildRequires:  knotifications-devel
BuildRequires:  ksvg-devel
BuildRequires:  kxmlgui-devel
BuildRequires:  layer-shell-qt-devel
BuildRequires:  libkscreen-devel
BuildRequires:  libplasma-devel
BuildRequires:  pam-devel
BuildRequires:  pam_wrapper-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel

%description
Library and components that implement a secure lock screen for Plasma.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KScreenLocker) = %{version}

%description devel
Headers and CMake config files for kscreenlocker.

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
%{_libdir}/libKScreenLocker.so.*
%{_libexecdir}/kcheckpass
%{_libexecdir}/kscreenlocker_greet
%{_qt6_archdatadir}/qml/org/kde/kscreenlocker/
%{_datadir}/kscreenlocker/
%{_datadir}/kcmkeys/
%{_datadir}/qlogging-categories6/
%{_userunitdir}/
%{_prefix}/lib/pam.d/
%{_sysconfdir}/pam.d/

%files devel
%{_includedir}/KScreenLocker/
%{_libdir}/libKScreenLocker.so
%{_libdir}/cmake/KScreenLocker/

%changelog
%autochangelog
