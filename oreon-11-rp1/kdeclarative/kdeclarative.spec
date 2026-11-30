# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9e187056b3e1d49ecde29b30e4a4f5f2633639b622dd596369eac86c45c7f167

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kdeclarative
Version:        6.32.0
Release:        1%{?dist}
Summary:        Integration of QML and KDE workspaces
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/kdeclarative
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
BuildRequires:  kglobalaccel-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kwidgetsaddons-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

%description
KDE Frameworks integration between QML and KDE workspace components.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kconfig-devel
Requires:       qt6-qtdeclarative-devel
Provides:       cmake(KF6Declarative) = %{version}
Provides:       cmake(CalendarEvents) = %{version}

%description devel
Headers and CMake config files for kdeclarative.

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
%{_libdir}/libKF6*.so.6*
%{_qt6_archdatadir}/qml/org/kde/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6Declarative/
%{_libdir}/cmake/CalendarEvents/

%changelog
%autochangelog
