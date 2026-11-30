# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7d8bf911d600bd695d2c9a9bdd0ff26e40092195aa18926adf89aef46a330e84

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           ktextwidgets
Version:        6.32.0
Release:        1%{?dist}
Summary:        Text editing widgets
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/ktextwidgets
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kcompletion-devel
BuildRequires:  kconfig-devel
BuildRequires:  kconfigwidgets-devel
BuildRequires:  ki18n-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtspeech-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  sonnet-devel

%description
KDE Frameworks widgets for text editing, including spell checking integration.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       sonnet-devel
Requires:       ki18n-devel
Provides:       cmake(KF6TextWidgets) = %{version}

%description devel
Headers and CMake config files for ktextwidgets.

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
%{_libdir}/libKF6TextWidgets.so.6*
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6TextWidgets/

%changelog
%autochangelog
