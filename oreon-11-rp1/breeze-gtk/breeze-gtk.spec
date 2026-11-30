# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9b96db2c0dd1a6ca018f9bb1cea4ed0947f140cd30f2106d9652448202e47c50

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           breeze-gtk
Version:        6.8.3
Release:        1%{?dist}
Summary:        Breeze widget theme for GTK applications
License:        CC0-1.0
URL:            https://invent.kde.org/plasma/breeze-gtk
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  breeze-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  sassc
BuildRequires:  breeze

%description
Breeze widget theme so GTK applications match the Plasma desktop.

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
%{_datadir}/themes/Breeze*/

%changelog
%autochangelog
