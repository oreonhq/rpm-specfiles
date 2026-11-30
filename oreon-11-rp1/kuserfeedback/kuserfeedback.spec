# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 156cadff9de487538440a7f6cfce4a4f0240dc22ccbe4d48f37fb1bd84c75ee5

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kuserfeedback
Version:        6.32.0
Release:        1%{?dist}
Summary:        Framework for collecting user feedback
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/kuserfeedback
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  bison
BuildRequires:  flex
BuildRequires:  gettext
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

%description
KUserFeedback allows applications to collect user feedback and telemetry with user consent, including QML bindings and widgets.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6UserFeedback) = %{version}

%description devel
Headers and CMake config files for kuserfeedback.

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
%ctest

%ldconfig_scriptlets

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_libdir}/libKF6UserFeedback*.so.6*
%{_qt6_archdatadir}/qml/org/kde/userfeedback/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6UserFeedback/

%changelog
%autochangelog
