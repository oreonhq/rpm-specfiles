# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a2751f8f9140de381422751d3407f812e1e7221800f227d05604337061ded63b
%global debug_package %{nil}

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           ocean-sound-theme
Version:        6.8.4
Release:        1%{?dist}
Summary:        Ocean sound theme for KDE Plasma
License:        CC-BY-SA-4.0
URL:            https://invent.kde.org/plasma/ocean-sound-theme
Source0:        https://download.kde.org/stable/plasma/6.8.4/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  extra-cmake-modules
BuildRequires:  qt6-qtbase-devel

%description
The Ocean sound theme used by KDE Plasma.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake
%cmake_build

%install
%cmake_install
%oreon_autosplit

%oreon_files
%license LICENSES/*
%doc README.md

%changelog
%autochangelog
