# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 91ee15856bb831d1f4022fb45c8b29b15be6e9330bbc8447fadeee9d6f16ab27

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           knewstuff
Version:        6.32.0
Release:        1%{?dist}
Summary:        Framework for downloading and sharing additional application data
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/knewstuff
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  attica-devel
BuildRequires:  karchive-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kirigami-devel
BuildRequires:  kpackage-devel
BuildRequires:  kwidgetsaddons-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  syndication-devel

%description
KDE Frameworks library for downloading and sharing additional application data.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       attica-devel
Requires:       kcoreaddons-devel
Requires:       qt6-qtbase-devel
Provides:       cmake(KF6NewStuff) = %{version}
Provides:       cmake(KF6NewStuffCore) = %{version}

%description devel
Headers and CMake config files for knewstuff.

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
%{_bindir}/knewstuff-dialog6
%{_libdir}/libKF6NewStuffCore.so.6*
%{_libdir}/libKF6NewStuffWidgets.so.6*
%{_qt6_archdatadir}/qml/org/kde/newstuff/
%{_datadir}/qlogging-categories6/
%{_datadir}/applications/
%{_datadir}/kf6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6NewStuff/
%{_libdir}/cmake/KF6NewStuffCore/

%changelog
%autochangelog
