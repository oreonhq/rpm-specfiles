# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3e2038802b7317ffdd11d43282e92447dd8586bb564561b95e3273879d27f918

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-workspace
Version:        6.8.4
Release:        1%{?dist}
Summary:        KDE Plasma Workspace
License:        MIT AND GPL-3.0-only AND LGPL-3.0-only
URL:            https://invent.kde.org/plasma/plasma-workspace
Source0:        https://download.kde.org/stable/plasma/6.8.4/%{name}-%{version}.tar.xz
Patch0:         228a11fe-no-forced-asan-tests.patch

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
BuildRequires:  plasma-wayland-protocols-devel
BuildRequires:  plasma5support-devel
BuildRequires:  prison-devel
BuildRequires:  qcoro-devel
BuildRequires:  qt6-qt5compat-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtlocation-devel
BuildRequires:  qt6-qtpositioning-devel
BuildRequires:  qt6-qtshadertools-devel
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  union-devel
BuildRequires:  wayland-protocols
BuildRequires:  dbus-devel
BuildRequires:  libicu-devel
BuildRequires:  libX11-devel
BuildRequires:  libxcb-devel
BuildRequires:  polkit-qt-1-devel
BuildRequires:  systemd-devel
BuildRequires:  wayland-devel
BuildRequires:  xcb-util-cursor-devel
BuildRequires:  xcb-util-devel
BuildRequires:  xcb-util-image-devel
BuildRequires:  xcb-util-wm-devel
BuildRequires: dbus-daemon
BuildRequires: dbus-x11
BuildRequires: python3-gobject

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
%oreon_autosplit


%check
export QT_QPA_PLATFORM=offscreen
export XDG_RUNTIME_DIR=/tmp
dbus-run-session -- ctest --test-dir %{__cmake_builddir} --output-on-failure --force-new-ctest-process -E "(^tasksmodeltest$|shelltest|tst_triangleFilter|systemtraymodeltest|testimagefinder|testimagelistmodel|testpackageimagelistmodel|testimageproxymodel|testslidemodel|testrunnermodel|keystatetest|lockedtest|klipper*|dbusmethodcalltest|dbusservicewatchertest|fetchinitialplayertest|dbussignalwatchertest|servicerunnertest|lookandfeel-kcmTest|dbuspropertiestest|lookandfeelmanagertest|testimagebackend|locationsrunnertest|testimagefrontend)" -j1

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*
%doc README.md

%oreon_files devel

%changelog
%autochangelog
