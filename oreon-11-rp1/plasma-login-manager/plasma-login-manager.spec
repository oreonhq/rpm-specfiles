# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5969f5a6bbf23a911db5dc1a44cc0ba6f341ce3af8edfe3374d75610b39a8d9d

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-login-manager
Version:        6.8.3
Release:        1%{?dist}
Summary:        Display manager for KDE Plasma
License:        GPL-2.0-or-later AND MIT
URL:            https://invent.kde.org/plasma/plasma-login-manager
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
BuildRequires:  kdbusaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  kpackage-devel
BuildRequires:  kscreen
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
BuildRequires:  systemd-devel
Requires:       kwin
Requires:       plasma-workspace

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

%find_lang %{name} --all-name --with-qt

%check
export QT_QPA_PLATFORM=offscreen
%ctest

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_bindir}/
%{_libexecdir}/
%{_libdir}/qt6/plugins/
%{_qt6_archdatadir}/qml/
%{_datadir}/dbus-1/
%{_datadir}/plasma/
%{_datadir}/plasmalogin/
%{_prefix}/lib/pam.d/plasmalogin
%{_prefix}/lib/pam.d/plasmalogin-autologin
%{_prefix}/lib/pam.d/plasmalogin-greeter
%{_sysusersdir}/
%{_tmpfilesdir}/
%{_unitdir}/
%{_userunitdir}/
%{_datadir}/qlogging-categories6/

%changelog
%autochangelog
