# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 12c3562051fe099521b47f408633c649c8d96cc726f1629a81129ec12f895657

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-setup
Version:        6.8.3
Release:        5%{?dist}
Summary:        Initial setup wizard for KDE Plasma
License:        GPL-2.0-or-later
URL:            https://invent.kde.org/plasma/plasma-setup
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz
Patch0:         plasma-setup-qtgui-qmldep.patch
Patch1:         plasma-setup-wallpaper.patch
Patch2:         plasma-setup-helper-path.patch
Patch3:         plasma-setup-oreon-lookandfeel.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  kauth-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kpackage-devel
BuildRequires:  kconfig-devel
BuildRequires:  libkscreen-devel
BuildRequires:  plasma-workspace-devel
BuildRequires:  plasma-desktop
Requires:       dbus
Requires:       polkit
Requires:       oreon-backgrounds

%description
Out-of-the-box first-boot wizard for systems using KDE Plasma.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DKDE_INSTALL_LIBEXECDIR:PATH=%{_libexecdir} \
  -DBUILD_TESTING=OFF
%cmake_build

%install
%cmake_install
rm -f %{buildroot}%{_libdir}/libcomponentspluginplugin.a
%oreon_autosplit skip:%{_sysconfdir}/xdg/plasmasetuprc

%check
helper=%{_libexecdir}/kf6/kauth/plasma-setup-auth-helper
test -x "%{buildroot}$helper"
grep -Fxq "Exec=$helper" %{buildroot}%{_datadir}/dbus-1/system-services/org.kde.plasmasetup.service

%oreon_files
%license LICENSES/*
%config(noreplace) %{_sysconfdir}/xdg/plasmasetuprc

%changelog
%autochangelog
