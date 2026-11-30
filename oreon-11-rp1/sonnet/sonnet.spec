# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash cae2686b18f41bde6494f353e1dccc5f045e9748b63175a9ff539b3bc93466f1

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           sonnet
Version:        6.32.0
Release:        1%{?dist}
Summary:        KDE multi-language spell checker
License:        LGPL-2.1-only AND BSD-3-Clause AND LGPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/sonnet
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  aspell
BuildRequires:  aspell-devel
BuildRequires:  aspell-en
BuildRequires:  pkgconfig(hunspell)

%description
Sonnet is a plugin-based spell checking library for Qt-based applications.
It supports aspell and hunspell backends.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6Sonnet) = %{version}

%description devel
Headers and CMake config files for sonnet.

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
%{_libdir}/libKF6SonnetCore.so.6*
%{_libdir}/libKF6SonnetUi.so.6*
%{_libdir}/qt6/plugins/kf6/sonnet/
%{_qt6_archdatadir}/qml/org/kde/sonnet/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6Sonnet/
%{_libdir}/qt6/mkspecs/modules/qt_Sonnet*.pri
%{_libdir}/qt6/plugins/designer/sonnet*.so

%changelog
%autochangelog
