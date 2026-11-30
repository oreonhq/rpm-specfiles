# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b574b381e7510cf3b14d6a16f6ed5670220f10df7f2494c21a579d20ca1d017f

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           ki18n
Version:        6.32.0
Release:        1%{?dist}
Summary:        KDE Frameworks internationalization library
License:        LGPL-2.0-or-later AND (LGPL-2.1-only OR LGPL-3.0-or-later)
URL:            https://invent.kde.org/frameworks/ki18n
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  python3
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel
Requires:       iso-codes

%description
KI18n provides functionality for internationalizing KDE applications, including locale data and QML bindings.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6I18n) = %{version}

%description devel
Headers and CMake config files for ki18n.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install

%find_lang %{name}

%check
%ctest

%ldconfig_scriptlets

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_libdir}/libKF6I18n.so.6*
%{_libdir}/libKF6I18nLocaleData.so.6*
%{_libdir}/libKF6I18nQml.so.6*
%{_qt6_plugindir}/kf6/ktranscript.so
%{_qt6_archdatadir}/qml/org/kde/i18n/
%{_qt6_archdatadir}/qml/org/kde/ki18n/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6I18n/

%changelog
%autochangelog
