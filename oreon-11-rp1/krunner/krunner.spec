# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5f9729b5f160fdf17c676b8dd1c5edad861576d4793c1a20cd0cb23ff9d2052b

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           krunner
Version:        6.32.0
Release:        1%{?dist}
Summary:        Framework for providing actions from a string query
License:        LGPL-2.1-only AND LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/krunner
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
BuildRequires:  ki18n-devel
BuildRequires:  kitemmodels-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  plasma-activities-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

%description
KDE Frameworks library for offering actions in response to a string query.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kcoreaddons-devel
Provides:       cmake(KF6Runner) = %{version}

%description devel
Headers and CMake config files for krunner.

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
%{_libdir}/libKF6Runner.so.6*
%{_qt6_archdatadir}/qml/org/kde/runnermodel/
%{_datadir}/qlogging-categories6/
%{_datadir}/krunner/
%{_datadir}/kf6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6Runner/

%changelog
%autochangelog
