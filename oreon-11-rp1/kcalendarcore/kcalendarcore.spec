# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 65c7b0111140833a0a54cbbc303890e03d3d91469ace4e272e1b76aa2135dba7

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check

Name:           kcalendarcore
Version:        6.32.0
Release:        1%{?dist}
Summary:        Calendar access library
License:        LGPL-2.0-or-later
URL:            https://invent.kde.org/frameworks/kcalendarcore
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  pkgconfig(libical)
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

BuildRequires:  python3-devel
BuildRequires:  cmake(Shiboken6)
BuildRequires:  cmake(PySide6)

%description
KCalendarCore is a library for accessing and handling calendar data, built on libical, with optional QML bindings.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6CalendarCore) = %{version}

%description devel
Headers and CMake config files for kcalendarcore.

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
%if %{with check}
%ctest
%endif

%ldconfig_scriptlets

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_libdir}/libKF6CalendarCore.so.6*
%{_qt6_archdatadir}/qml/org/kde/calendarcore/
%{_datadir}/qlogging-categories6/

%{python3_sitearch}/KCalendarCore*

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6CalendarCore/

%changelog
%autochangelog
