# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 16c5ad917bde2ed795942dacba76654819ddc6a1566842325ef34e0b553ef138
%global debug_package %{nil}

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-wayland-protocols
Version:        1.23.0
Release:        1%{?dist}
Summary:        Plasma-specific Wayland protocol definitions
License:        LGPL-2.1-or-later AND MIT AND BSD-3-Clause AND CC0-1.0 AND MIT-CMU
URL:            https://invent.kde.org/libraries/plasma-wayland-protocols
Source0:        https://download.kde.org/stable/plasma-wayland-protocols/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  qt6-qtbase-devel
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-scanner)

%description
XML definitions of Wayland protocols used by the Plasma desktop and
other KDE software, for use with wayland-scanner.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}
Provides:       cmake(PlasmaWaylandProtocols) = %{version}

%description devel
CMake package configuration for plasma-wayland-protocols.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install

%check
%ctest

%files
%license COPYING.LIB LICENSES/*
%doc README.md
%{_datadir}/plasma-wayland-protocols/

%files devel
%{_datadir}/cmake/PlasmaWaylandProtocols/

%changelog
%autochangelog
