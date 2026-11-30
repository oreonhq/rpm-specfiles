# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 0b4f536509aa030bac53230a625320ec56ea7bb418c27e4a093399cfbf8ce9e6

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           systemsettings
Version:        6.8.3
Release:        1%{?dist}
Summary:        KDE System Settings
License:        GPL-2.0-or-later
URL:            https://invent.kde.org/plasma/systemsettings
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
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kdoctools-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kio-devel
BuildRequires:  kirigami-devel
BuildRequires:  kitemmodels-devel
BuildRequires:  kitemviews-devel
BuildRequires:  kpackage-devel
BuildRequires:  krunner-devel
BuildRequires:  kxmlgui-devel
BuildRequires:  plasma-activities-devel
BuildRequires:  plasma-workspace-devel
BuildRequires:  qt6-qtdeclarative-devel
Requires:       plasma-workspace

%description
The System Settings application for configuring the Plasma desktop.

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

%ldconfig_scriptlets

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_bindir}/systemsettings
%{_bindir}/kcmshell6
%{_libdir}/libsystemsettingsview.so.*
%{_libdir}/qt6/plugins/
%{_qt6_archdatadir}/qml/
%{_datadir}/applications/
%{_datadir}/kglobalaccel/
%{_datadir}/metainfo/
%{_datadir}/qlogging-categories6/
%{_datadir}/zsh/

%changelog
%autochangelog
