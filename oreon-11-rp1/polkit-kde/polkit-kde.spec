# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 59abbe4c339966f5961daf0f7151b29b67d749c4f7e78e821af287ea96cab4b3

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global base_name polkit-kde-agent-1

Name:           polkit-kde
Version:        6.8.3
Release:        1%{?dist}
Summary:        PolicyKit integration for KDE Desktop
License:        GPL-2.0-or-later AND CC0-1.0
URL:            https://invent.kde.org/plasma/%{base_name}
Source0:        https://download.kde.org/stable/plasma/%{version}/%{base_name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  knotifications-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  polkit-qt-1-devel

Requires:       polkit
Requires:       kirigami

Provides:       polkit-agent = %{version}-%{release}

%description
Provides Policy Kit Authentication Agent that nicely fits to KDE.

%prep
%oreon_sha256
%autosetup -n %{base_name}-%{version} -p1

%build
%cmake
%cmake_build

%install
%cmake_install
%oreon_filelist

%oreon_files
%license LICENSES/*

%changelog
%autochangelog
