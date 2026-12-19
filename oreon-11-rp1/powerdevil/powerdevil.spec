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
BuildRequires:  plasma-wayland-protocols-devel
BuildRequires:  plasma-workspace-devel
BuildRequires:  qcoro-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  systemd-devel
BuildRequires:  wayland-devel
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
%oreon_filelist
grep -vxF '%{_libexecdir}/org_kde_powerdevil' %{_builddir}/%{name}.files > %{_builddir}/%{name}.files.new || true
mv %{_builddir}/%{name}.files.new %{_builddir}/%{name}.files


%check
export QT_QPA_PLATFORM=offscreen
%ctest -E "(default_configs_can_suspend_to_ram|activities$|activities_no_double_migration|profiles$|profiles_more)"

%oreon_files
%license LICENSES/*
%doc README.md
%attr(0755,root,root) %caps(cap_wake_alarm=ep) %{_libexecdir}/org_kde_powerdevil

%changelog
%autochangelog
