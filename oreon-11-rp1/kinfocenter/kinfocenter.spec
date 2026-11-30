# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f14e80ce9c634ed5316dba727e3216ef734c7f0827dd2140596215009ba31a03

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kinfocenter
Version:        6.8.3
Release:        1%{?dist}
Summary:        Utility providing information about your system
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://invent.kde.org/plasma/kinfocenter
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kauth-devel
BuildRequires:  kcmutils-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kdoctools-devel
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  kirigami-addons-devel
BuildRequires:  libusb1-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtgraphs-devel
Requires:       kdeclarative
Requires:       qt6-qtgraphs
Requires:       systemsettings

%description
A utility that shows information about the computer hardware and software.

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

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_bindir}/kinfocenter
%{_libexecdir}/
%{_libdir}/qt6/plugins/
%{_qt6_archdatadir}/qml/
%{_datadir}/applications/
%{_datadir}/kglobalaccel/
%{_datadir}/kinfocenter/
%{_datadir}/metainfo/
%{_datadir}/plasma/
%{_datadir}/qlogging-categories6/

%changelog
%autochangelog
