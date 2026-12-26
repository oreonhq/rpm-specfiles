# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 992ccbe561d4128250a0ebb6305688c0a8132829a1e7a86da7fd684249da04b3

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-login-manager
Version:        6.8.4
Release:        1%{?dist}
Summary:        Display manager for KDE Plasma
License:        GPL-2.0-or-later AND MIT
URL:            https://invent.kde.org/plasma/plasma-login-manager
Source0:        https://download.kde.org/stable/plasma/6.8.4/%{name}-%{version}.tar.xz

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
BuildRequires:  kdbusaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  kpackage-devel
BuildRequires:  libkscreen-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  layer-shell-qt-devel
BuildRequires:  libplasma-devel
BuildRequires:  libXau-devel
BuildRequires:  pam-devel
BuildRequires:  plasma-workspace-devel
BuildRequires:  python3-docutils
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtshadertools-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  libxcb-devel
BuildRequires:  systemd
BuildRequires:  systemd-devel
Requires:       kwin
Requires:       pam
Requires:       plasma-workspace
Requires:       qt6-qtwayland

%description
A display manager for KDE Plasma, with a greeter and a System Settings module.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON \
  -DINSTALL_PAM_CONFIGURATION=OFF
%cmake_build

%install
%cmake_install
install -d %{buildroot}%{_prefix}/lib/pam.d
install -m644 data/pam/fedora/plasmalogin %{buildroot}%{_prefix}/lib/pam.d/plasmalogin
install -m644 data/pam/fedora/plasmalogin-autologin %{buildroot}%{_prefix}/lib/pam.d/plasmalogin-autologin
install -m644 data/pam/fedora/plasmalogin-greeter %{buildroot}%{_prefix}/lib/pam.d/plasmalogin-greeter
%oreon_filelist


%check
export QT_QPA_PLATFORM=offscreen
%ctest

%oreon_files
%license LICENSES/*
%doc README.md

%changelog
%autochangelog
