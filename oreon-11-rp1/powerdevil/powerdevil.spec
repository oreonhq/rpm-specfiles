# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash c197615be2f1b203ed715ea038e0bafd09d88f7faf3e7cdb5423a519fcfdfe6e

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           powerdevil
Version:        6.8.3
Release:        1%{?dist}
Summary:        Plasma power management daemon
License:        GPL-2.0-or-later AND LGPL-2.0-or-later
URL:            https://invent.kde.org/plasma/powerdevil
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  ddcutil-devel
BuildRequires:  kauth-devel
BuildRequires:  kcmutils-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kdoctools-devel
BuildRequires:  kglobalaccel-devel
BuildRequires:  ki18n-devel
BuildRequires:  kidletime-devel
BuildRequires:  kio-devel
BuildRequires:  kirigami-devel
BuildRequires:  kitemmodels-devel
BuildRequires:  knotifications-devel
BuildRequires:  krunner-devel
BuildRequires:  kxmlgui-devel
BuildRequires:  libcap-devel
BuildRequires:  libkscreen-devel
BuildRequires:  libplasma-devel
BuildRequires:  plasma-activities-devel
BuildRequires:  plasma-wayland-protocols
BuildRequires:  plasma-workspace-devel
BuildRequires:  qcoro-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtwayland-devel
Requires:       upower

%description
Power consumption settings and a power management daemon for Plasma.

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
%attr(0755,root,root) %caps(cap_wake_alarm=ep) %{_libexecdir}/org_kde_powerdevil
%{_bindir}/
%{_libdir}/qt6/plugins/
%{_qt6_archdatadir}/qml/
%{_datadir}/applications/
%{_datadir}/dbus-1/
%{_datadir}/kauth/
%{_datadir}/metainfo/
%{_datadir}/plasma/
%{_datadir}/polkit-1/
%{_datadir}/qlogging-categories6/
%{_sysconfdir}/xdg/
%{_userunitdir}/

%changelog
%autochangelog
