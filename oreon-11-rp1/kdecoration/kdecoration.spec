# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 77435cc9dda43ff14e6b99cfb08498ace7730f995fc4ab4c21d6be2d1a6c73a1

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kdecoration
Version:        6.8.3
Release:        1%{?dist}
Summary:        Plugin-based library to create window decorations
License:        LGPL-2.1-only OR LGPL-3.0-only
URL:            https://invent.kde.org/plasma/kdecoration
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  ki18n-devel
BuildRequires:  qt6-qtbase-devel

%description
A plugin-based library for creating window decorations in KDE Plasma.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtbase-devel
Provides:       cmake(KDecoration3) = %{version}

%description devel
Headers and CMake config files for kdecoration.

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
%{_libdir}/libkdecorations3.so.*
%{_libdir}/libkdecorations3private.so.*
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KDecoration3/
%{_includedir}/kdecoration3/
%{_libdir}/libkdecorations3.so
%{_libdir}/libkdecorations3private.so
%{_libdir}/cmake/KDecoration3/

%changelog
%autochangelog
