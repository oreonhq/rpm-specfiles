# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e3eb79c27aee104ae8e69bca5f1e1e0265b32803051b1947d7352b412f4e23d4

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xdg-desktop-portal-kde
Version:        6.8.4
Release:        1%{?dist}
Summary:        Qt/KF6 backend for xdg-desktop-portal
License:        LGPL-2.0-or-later
URL:            https://invent.kde.org/plasma/xdg-desktop-portal-kde
Source0:        https://download.kde.org/stable/plasma/6.8.4/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  cups-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kcrash-devel
BuildRequires:  kglobalaccel-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kio-devel
BuildRequires:  kirigami-devel
BuildRequires:  knotifications-devel
BuildRequires:  kpipewire-devel
BuildRequires:  kstatusnotifieritem-devel
BuildRequires:  kwayland-devel
BuildRequires:  plasma-wayland-protocols-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  wayland-protocols
BuildRequires: dbus-daemon
BuildRequires: python3-gobject
Requires:       kiconthemes
Requires:       plasma-workspace
Requires:       xdg-desktop-portal

%description
A backend implementation for xdg-desktop-portal using Qt and KDE Frameworks.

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
dbus-run-session -- ctest --test-dir %{__cmake_builddir} --output-on-failure --force-new-ctest-process %{?_smp_mflags}

%oreon_files
%license LICENSES/*
%doc README.md

%changelog
%autochangelog
