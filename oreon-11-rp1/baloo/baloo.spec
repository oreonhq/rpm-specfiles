# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 305c0e41dab070cac27d2e9530a81aab95157dd76c1c00ffe87d1ad08734dad7

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           baloo
Version:        6.32.0
Release:        1%{?dist}
Summary:        Framework for searching and metadata
License:        LGPL-3.0-only AND (GPL-2.0-only OR GPL-3.0-only)
URL:            https://invent.kde.org/frameworks/baloo
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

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
BuildRequires:  kfilemetadata-devel
BuildRequires:  ki18n-devel
BuildRequires:  kidletime-devel
BuildRequires:  kio-devel
BuildRequires:  lmdb-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  solid-devel

%description
KDE Frameworks library and services for file indexing, searching, and metadata.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtbase-devel
Requires:       kcoreaddons-devel
Requires:       kfilemetadata-devel
Requires:       lmdb-devel
Provides:       cmake(KF6Baloo) = %{version}

%description devel
Headers and CMake config files for baloo.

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
%{_bindir}/balooctl6
%{_bindir}/baloodb
%{_bindir}/baloosearch6
%{_bindir}/balooshow6
%{_libexecdir}/kf6/
%{_libdir}/libKF6Baloo.so.6*
%{_libdir}/libKF6BalooEngine.so.6*
%{_libdir}/qt6/plugins/kf6/
%{_qt6_archdatadir}/qml/org/kde/baloo/
%{_datadir}/qlogging-categories6/
%{_datadir}/dbus-1/
%{_userunitdir}/
%{_datadir}/knotifications6/
%{_sysconfdir}/xdg/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6Baloo/

%changelog
%autochangelog
