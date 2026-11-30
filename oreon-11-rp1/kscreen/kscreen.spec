# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 866dead8b6bb3f974a64f18c930e219b358118213e510fcdaabafc37ee7a8a73

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kscreen
Version:        6.8.3
Release:        1%{?dist}
Summary:        KDE screen management
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://invent.kde.org/plasma/kscreen
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kcmutils-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kglobalaccel-devel
BuildRequires:  ki18n-devel
BuildRequires:  kitemmodels-devel
BuildRequires:  ksvg-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  kxmlgui-devel
BuildRequires:  layer-shell-qt-devel
BuildRequires:  libkscreen-devel
BuildRequires:  libplasma-devel
BuildRequires:  plasma5support-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtsensors-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  wayland-protocols
BuildRequires:  xcb-util-devel
Requires:       kdeclarative
Requires:       kimageformats
Requires:       plasma5support

%description
Screen management for KDE Plasma, including a configuration module and daemon.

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
%{_bindir}/
%{_libdir}/qt6/plugins/
%{_qt6_archdatadir}/qml/
%{_datadir}/applications/
%{_datadir}/kglobalaccel/
%{_datadir}/plasma/
%{_datadir}/qlogging-categories6/
%{_userunitdir}/

%changelog
%autochangelog
