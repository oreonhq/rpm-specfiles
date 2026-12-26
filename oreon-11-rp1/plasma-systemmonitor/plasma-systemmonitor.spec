# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 754807bb2b8a365b9362d1a2af1d3acba96b97be3cd78073830118da7e795541

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-systemmonitor
Version:        6.8.4
Release:        1%{?dist}
Summary:        KDE system resource usage monitor
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://apps.kde.org/plasma-systemmonitor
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
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kglobalaccel-devel
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  kirigami-addons-devel
BuildRequires:  kirigami-devel
BuildRequires:  kitemmodels-devel
BuildRequires:  knewstuff-devel
BuildRequires:  kpackage-devel
BuildRequires:  kservice-devel
BuildRequires:  libksysguard-devel
BuildRequires:  qt6-qtdeclarative-devel
Requires:       kquickcharts
Requires:       ksystemstats

%description
An interface for monitoring system sensors, process information, and other
system resources in KDE Plasma.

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
