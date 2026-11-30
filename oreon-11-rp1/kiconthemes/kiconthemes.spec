# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1bd4fe3246af5527c136afc650703e5231b8b2de32ca1eac48fa310adece8db8

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kiconthemes
Version:        6.32.0
Release:        1%{?dist}
Summary:        Icon GUI utilities
License:        LGPL-2.1-only
URL:            https://invent.kde.org/frameworks/kiconthemes
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  breeze-icons-devel
BuildRequires:  karchive-devel
BuildRequires:  kcolorscheme-devel
BuildRequires:  kconfigwidgets-devel
BuildRequires:  ki18n-devel
BuildRequires:  kwidgetsaddons-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  qt6-qttools-devel

%description
KDE Frameworks library for icon lookup, theming, and icon widgets.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kconfigwidgets-devel
Requires:       kwidgetsaddons-devel
Provides:       cmake(KF6IconThemes) = %{version}

%description devel
Headers and CMake config files for kiconthemes.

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
%{_bindir}/kiconfinder6
%{_bindir}/ksvg2icns
%{_libdir}/libKF6IconThemes.so.6*
%{_libdir}/libKF6IconWidgets.so.6*
%{_libdir}/qt6/plugins/iconengines/
%{_libdir}/qt6/plugins/kf6/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6IconThemes/

%changelog
%autochangelog
