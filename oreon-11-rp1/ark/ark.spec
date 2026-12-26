# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 09bf4fb6e0a5624c20de58c15fcbfce9e9d55ae5df9daeed289a253cea4dd463

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           ark
Version:        26.12.0
Release:        1%{?dist}
Summary:        KDE archive manager
License:        GPL-2.0-or-later
URL:            https://apps.kde.org/ark
Source0:        https://download.kde.org/stable/release-service/26.12.0/src/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  breeze-icons-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kdoctools-devel
BuildRequires:  kfilemetadata-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kio-devel
BuildRequires:  kparts-devel
BuildRequires:  kpty-devel
BuildRequires:  kservice-devel
BuildRequires:  kwidgetsaddons-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  libarchive-devel
BuildRequires:  libzip-devel
BuildRequires:  qt6-qtdeclarative-devel
Recommends:     zstd

%description
Ark is a graphical file compression and decompression utility for KDE.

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

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*

%changelog
%autochangelog
