# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 05f55fd1a20d8ca81b5030980fdb7c87147749230145bdb3745af2741d617f5c
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: hyprwayland-scanner
Version: 0.4.6
Release: 1%{?dist}
Summary: A hyprland version of wayland-scanner in and for C++
License: BSD-3-Clause
URL: https://github.com/hyprwm/hyprwayland-scanner
Source0: https://github.com/hyprwm/hyprwayland-scanner/archive/v0.4.6/hyprwayland-scanner-0.4.6.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: gcc-c++
BuildRequires: pkgconfig(pugixml)
%endif

%description
A hyprland version of wayland-scanner in and for C++

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_cmake \
  -DCMAKE_SKIP_RPATH=ON
%oreon_cmake_build

%install
%oreon_cmake_install
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license LICENSE
