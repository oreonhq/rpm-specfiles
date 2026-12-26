# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5e276ef81c74d4dc3202e6b36f9080d8a2eb44408ec5a7f8f77fc116ca6c8c67

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-integration
Version:        6.8.4
Release:        1%{?dist}
Summary:        Qt platform theme integration plugins for Plasma
License:        LGPL-2.0-or-later
URL:            https://invent.kde.org/plasma/plasma-integration
Source0:        https://download.kde.org/stable/plasma/6.8.4/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kconfig-devel
BuildRequires:  kconfigwidgets-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kio-devel
BuildRequires:  knotifications-devel
BuildRequires:  kstatusnotifieritem-devel
BuildRequires:  kxmlgui-devel
BuildRequires:  plasma-wayland-protocols-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  wayland-devel
BuildRequires:  libxcb-devel
BuildRequires:  libX11-devel
BuildRequires:  libXcursor-devel
BuildRequires: dbus-daemon
BuildRequires: breeze

%description
Qt platform theme integration plugins for the Plasma workspaces.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON \
  -DBUILD_QT5=OFF
%cmake_build

%install
%cmake_install
%oreon_filelist


%check
export QT_QPA_PLATFORM=offscreen
dbus-run-session -- ctest --test-dir %{__cmake_builddir} --output-on-failure --force-new-ctest-process %{?_smp_mflags} -E "(kdeplatformtheme|kfontsettingsdata|kfiledialog_unittest6|kfiledialogqml)"

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*
%doc README.md

%changelog
%autochangelog
