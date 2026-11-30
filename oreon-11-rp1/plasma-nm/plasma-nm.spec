# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash dd5e6e01efde63220110401f713165c77433ad7fb78664e3c94dc36bb4011554

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-nm
Version:        6.8.3
Release:        1%{?dist}
Summary:        Plasma NetworkManager integration
License:        GPL-2.0-or-later AND LGPL-2.0-or-later
URL:            https://invent.kde.org/plasma/plasma-nm
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kcmutils-devel
BuildRequires:  kcolorscheme-devel
BuildRequires:  kcompletion-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  kirigami-addons-devel
BuildRequires:  kirigami-devel
BuildRequires:  knotifications-devel
BuildRequires:  kquickcharts-devel
BuildRequires:  ksvg-devel
BuildRequires:  kwallet-devel
BuildRequires:  libplasma-devel
BuildRequires:  modemmanager-qt-devel
BuildRequires:  networkmanager-qt-devel
BuildRequires:  openconnect-devel
BuildRequires:  openssl-devel
BuildRequires:  prison-devel
BuildRequires:  qca-devel
BuildRequires:  qcoro-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtwebengine-devel
BuildRequires:  qtkeychain-devel
Requires:       prison

%description
NetworkManager integration for the Plasma desktop, including VPN plugins.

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
%{_bindir}/
%{_libdir}/qt6/plugins/
%{_qt6_archdatadir}/qml/
%{_datadir}/applications/
%{_datadir}/knotifications6/
%{_datadir}/plasma/
%{_datadir}/qlogging-categories6/

%changelog
%autochangelog
