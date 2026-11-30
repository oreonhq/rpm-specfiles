# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e32e074d79159f584c3098de550a2de46142049234602dffd50596c574816e5b

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-integration
Version:        6.8.3
Release:        1%{?dist}
Summary:        Qt platform theme integration plugins for Plasma
License:        LGPL-2.0-or-later
URL:            https://invent.kde.org/plasma/plasma-integration
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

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
BuildRequires:  plasma-wayland-protocols
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  wayland-devel
BuildRequires:  libxcb-devel
BuildRequires:  libX11-devel
BuildRequires:  libXcursor-devel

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

%find_lang %{name} --all-name --with-qt

%check
export QT_QPA_PLATFORM=offscreen
%ctest

%ldconfig_scriptlets

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_libdir}/qt6/plugins/platformthemes/
%{_libdir}/qt6/plugins/styles/
%{_libdir}/qt6/plugins/kf6/
%{_datadir}/qlogging-categories6/

%changelog
%autochangelog
