# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 52c3bdbe75f986b796fabf326c4414a07d0fecb5fb066844c5673c0b91fbb36b

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check

Name:           bluedevil
Version:        6.8.3
Release:        1%{?dist}
Summary:        Plasma Bluetooth integration
License:        GPL-2.0-or-later AND LGPL-2.0-or-later
URL:            https://invent.kde.org/plasma/bluedevil
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  bluez-qt-devel
BuildRequires:  kcmutils-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kdoctools-devel
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  kirigami-devel
BuildRequires:  knotifications-devel
BuildRequires:  ksvg-devel
BuildRequires:  kwidgetsaddons-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  libplasma-devel
BuildRequires:  qt6-qtdeclarative-devel
Requires:       kdeclarative

%description
Bluetooth integration for the Plasma desktop.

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
export QT_QPA_PLATFORM=offscreen
%ctest
%endif

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_bindir}/
%{_libdir}/qt6/plugins/
%{_qt6_archdatadir}/qml/
%{_datadir}/applications/
%{_datadir}/knotifications6/
%{_datadir}/metainfo/
%{_datadir}/plasma/
%{_datadir}/qlogging-categories6/
%{_userunitdir}/

%changelog
%autochangelog
