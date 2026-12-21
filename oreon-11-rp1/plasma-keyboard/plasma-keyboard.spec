# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ec54e6b2d163daf5288cab20ccc7043823dc0e2a3fa431eb2499d7945fa820bb

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-keyboard
Version:        6.8.3
Release:        1%{?dist}
Summary:        Plasma on-screen keyboard
License:        GPL-2.0-or-later
URL:            https://invent.kde.org/plasma/plasma-keyboard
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
BuildRequires:  kcoreaddons-devel
BuildRequires:  kcrash-devel
BuildRequires:  ki18n-devel
BuildRequires:  libplasma-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtvirtualkeyboard-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  wayland-protocols-devel

%description
Virtual on-screen keyboard for KDE Plasma based on Qt Virtual Keyboard.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=OFF
%cmake_build

%install
%cmake_install
%oreon_filelist

%oreon_files
%license LICENSES/*

%changelog
%autochangelog
