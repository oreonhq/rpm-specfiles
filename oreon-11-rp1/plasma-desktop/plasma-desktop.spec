# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash aa050cfb1005d6f806dc347bb11bc583d5360dd11d51b4501f6328aa7b26d370

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-desktop
Version:        6.8.3
Release:        6%{?dist}
Summary:        KDE Plasma Desktop
License:        GPL-2.0-only AND LGPL-2.1-only
URL:            https://invent.kde.org/plasma/plasma-desktop
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  attica-devel
BuildRequires:  baloo-devel
BuildRequires:  ibus-devel
BuildRequires:  kaccounts-integration-devel
BuildRequires:  kauth-devel
BuildRequires:  kcmutils-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kded-devel
BuildRequires:  kdoctools-devel
BuildRequires:  kglobalaccel-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kio-devel
BuildRequires:  kirigami-addons-devel
BuildRequires:  kirigami-devel
BuildRequires:  kitemmodels-devel
BuildRequires:  knewstuff-devel
BuildRequires:  knotifications-devel
BuildRequires:  knotifyconfig-devel
BuildRequires:  krunner-devel
BuildRequires:  kscreenlocker-devel
BuildRequires:  ksvg-devel
BuildRequires:  kwin-devel
BuildRequires:  kxmlgui-devel
BuildRequires:  libcanberra-devel
BuildRequires:  libksysguard-devel
BuildRequires:  libplasma-devel
BuildRequires:  libwacom-devel
BuildRequires:  libxkbcommon-devel
BuildRequires:  libxkbfile-devel
BuildRequires:  libX11-devel
BuildRequires:  libxcb-devel
BuildRequires:  plasma-activities-devel
BuildRequires:  plasma-activities-stats-devel
BuildRequires:  plasma-wayland-protocols-devel
BuildRequires:  plasma-workspace-devel
BuildRequires:  plasma5support-devel
BuildRequires:  polkit-qt-1-devel
BuildRequires:  qqc2-desktop-style-devel
BuildRequires:  qt6-qt5compat-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtshadertools-devel
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  sdl2-compat-devel
BuildRequires:  sonnet-devel
BuildRequires:  systemd-devel
BuildRequires:  wayland-devel
BuildRequires:  wayland-protocols
BuildRequires:  xcb-util-devel
BuildRequires:  xcb-util-keysyms-devel
BuildRequires:  xcb-util-wm-devel
BuildRequires: dbus-daemon
BuildRequires: iso-codes
Requires:       plasma-integration
Requires:       kde-cli-tools
Requires:       fonts-hack-ttf
Requires:       fonts-noto
Requires:       fonts-noto-emoji-ttf
Requires:       bluez
Requires:       bluedevil
Requires:       xdg-user-dirs

%description
The Plasma Desktop workspace, shell, and configuration modules.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install
%oreon_filelist


%check
export QT_QPA_PLATFORM=offscreen
dbus-run-session -- ctest --test-dir %{__cmake_builddir} --output-on-failure --force-new-ctest-process %{?_smp_mflags} -E "(kcm-keyboard-keyboard_memory_persister_test|tst_calibrationtool)"

%oreon_files
%license LICENSES/*
%doc README.md

%changelog
%autochangelog
