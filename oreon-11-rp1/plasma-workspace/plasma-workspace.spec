# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3f984e2d960c252ee6353ef639807379c7d1bb2777fecedd047943209c52ffcb

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-workspace
Version:        6.8.3
Release:        1%{?dist}
Summary:        KDE Plasma Workspace
License:        MIT AND GPL-3.0-only AND LGPL-3.0-only
URL:            https://invent.kde.org/plasma/plasma-workspace
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  appmenu-gtk-module-devel
BuildRequires:  appstream-qt-devel
BuildRequires:  baloo-devel
BuildRequires:  breeze-devel
BuildRequires:  fontconfig-devel
BuildRequires:  karchive-devel
BuildRequires:  kauth-devel
BuildRequires:  kcmutils-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kdeclarative-devel
BuildRequires:  kded-devel
BuildRequires:  kdoctools-devel
BuildRequires:  kglobalaccel-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  kholidays-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kidletime-devel
BuildRequires:  kio-devel
BuildRequires:  kirigami-addons-devel
BuildRequires:  kirigami-devel
BuildRequires:  kitemmodels-devel
BuildRequires:  knewstuff-devel
BuildRequires:  knighttime-devel
BuildRequires:  knotifications-devel
BuildRequires:  knotifyconfig-devel
BuildRequires:  kparts-devel
BuildRequires:  kpipewire-devel
BuildRequires:  kquickcharts-devel
BuildRequires:  krunner-devel
BuildRequires:  kscreenlocker-devel
BuildRequires:  kstatusnotifieritem-devel
BuildRequires:  ksvg-devel
BuildRequires:  ktexteditor-devel
BuildRequires:  ktextwidgets-devel
BuildRequires:  kunitconversion-devel
BuildRequires:  kuserfeedback-devel
BuildRequires:  kwallet-devel
BuildRequires:  kwayland-devel
BuildRequires:  kwin-devel
BuildRequires:  layer-shell-qt-devel
BuildRequires:  libcanberra-devel
BuildRequires:  libICE-devel
BuildRequires:  libkexiv2-devel
BuildRequires:  libkscreen-devel
BuildRequires:  libksysguard-devel
BuildRequires:  libplasma-devel
BuildRequires:  libqalculate-devel
BuildRequires:  libSM-devel
BuildRequires:  networkmanager-qt-devel
BuildRequires:  phonon-devel
BuildRequires:  plasma-activities-devel
BuildRequires:  plasma-activities-stats-devel
BuildRequires:  plasma-wayland-protocols
BuildRequires:  plasma5support-devel
BuildRequires:  prison-devel
BuildRequires:  qcoro-devel
BuildRequires:  qt6-qt5compat-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtlocation-devel
BuildRequires:  qt6-qtpositioning-devel
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  union-devel
BuildRequires:  wayland-protocols
BuildRequires:  xcb-util-devel

%description
The Plasma workspace, shell, and session components.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(LibKWorkspace) = %{version}
Provides:       cmake(LibKLookAndFeel) = %{version}
Provides:       cmake(PlasmaNotifications) = %{version}
Provides:       cmake(PlasmaWeather) = %{version}

%description devel
Headers and CMake config files for plasma-workspace.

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
%{_bindir}/
%{_sbindir}/
%{_libdir}/libcolorcorrect.so.*
%{_libdir}/libkworkspace6.so.*
%{_libdir}/libnotificationmanager.so.*
%{_libdir}/libplasma*.so.*
%{_libdir}/libtaskmanager.so.*
%{_libdir}/libweather_ion.so.*
%{_libdir}/libkmpris.so.*
%{_libdir}/qt6/plugins/
%{_qt6_archdatadir}/qml/
%{_datadir}/applications/
%{_datadir}/dbus-1/
%{_datadir}/desktop-directories/
%{_datadir}/icons/
%{_datadir}/kpackage/
%{_datadir}/kconf_update/
%{_datadir}/kglobalaccel/
%{_datadir}/knsrcfiles/
%{_datadir}/knotifications6/
%{_datadir}/krunner/
%{_datadir}/kservicetypes5/
%{_datadir}/kservices6/
%{_datadir}/kxmlgui5/
%{_datadir}/metainfo/
%{_datadir}/plasma/
%{_datadir}/qlogging-categories6/
%{_datadir}/solid/
%{_datadir}/wayland-sessions/
%{_datadir}/xsessions/
%{_datadir}/zsh/
%{_datadir}/xdg-desktop-portal/
%{_sysconfdir}/xdg/
%{_userunitdir}/
%{_libexecdir}/

%files devel
%{_includedir}/
%{_libdir}/libcolorcorrect.so
%{_libdir}/libkworkspace6.so
%{_libdir}/libnotificationmanager.so
%{_libdir}/libplasma*.so
%{_libdir}/libtaskmanager.so
%{_libdir}/libweather_ion.so
%{_libdir}/libkmpris.so
%{_libdir}/cmake/

%changelog
%autochangelog
