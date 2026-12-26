# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 393a014fc24f6d9093e4ff1170f9d4de3667fd1ee367f9ac17ff2d55b9fdb1f0

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           ksystemstats
Version:        6.8.4
Release:        1%{?dist}
Summary:        KDE plugin-based system monitoring daemon
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://invent.kde.org/plasma/ksystemstats
Source0:        https://download.kde.org/stable/plasma/6.8.4/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  libcap
BuildRequires:  libcap-devel
BuildRequires:  libdrm-devel
BuildRequires:  systemd-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kio-devel
BuildRequires:  libksysguard-devel
BuildRequires:  libnl3-devel
BuildRequires:  lm_sensors-devel
BuildRequires:  networkmanager-qt-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  solid-devel

%description
A daemon that collects statistics about the running system for KDE Plasma.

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
