# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 25ec7e4f2d8104adb4583a30b5d516c699109bc2631b100e549ab1ea5b2607ff

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-pa
Version:        6.8.3
Release:        1%{?dist}
Summary:        Plasma PulseAudio integration
License:        GPL-2.0-or-later AND LGPL-2.0-or-later
URL:            https://invent.kde.org/plasma/plasma-pa
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  glib2-devel
BuildRequires:  kcmutils-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kdeclarative-devel
BuildRequires:  kdoctools-devel
BuildRequires:  kglobalaccel-devel
BuildRequires:  ki18n-devel
BuildRequires:  kstatusnotifieritem-devel
BuildRequires:  ksvg-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  libcanberra-devel
BuildRequires:  libplasma-devel
BuildRequires:  pulseaudio-libs-devel
BuildRequires:  pulseaudio-qt-devel
BuildRequires:  qt6-qtdeclarative-devel
Requires:       kirigami-addons
Requires:       kitemmodels

%description
PulseAudio volume control and a system tray applet for Plasma.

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
%{_libdir}/qt6/plugins/
%{_qt6_archdatadir}/qml/
%{_datadir}/applications/
%{_datadir}/kcmkeys/
%{_datadir}/metainfo/
%{_datadir}/plasma/
%{_datadir}/qlogging-categories6/

%changelog
%autochangelog
