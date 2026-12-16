# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e41ab206d89259fdf2059fdc523c39133e23ed9efa8b0ef0de9aeed61be96e72
%global debug_package %{nil}

Name: hyprland-protocols
Version: 0.8.0
Release: 2%{?dist}
Summary: Wayland protocol extensions used by Hyprland
License: BSD-3-Clause
URL: https://github.com/hyprwm/hyprland-protocols
Source0: https://github.com/hyprwm/hyprland-protocols/archive/v0.8.0/hyprland-protocols-0.8.0.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build

%description
Wayland protocol XML files for the Hyprland-specific extensions used by
Hyprland and its tools.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_cmake \
  -DCMAKE_INSTALL_DATADIR=share \
  -DCMAKE_SKIP_RPATH=ON
%oreon_cmake_build

%install
%oreon_cmake_install
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license LICENSE
