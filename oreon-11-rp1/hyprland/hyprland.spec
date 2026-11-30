# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 34dbec0738ab88c8228caf89385662688ab1601ea58fbe5c60a6b6ab383db46d
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: hyprland
Version: 0.57.2
Release: 1%{?dist}
Summary: Dynamic tiling Wayland compositor
License: BSD-3-Clause
URL: https://github.com/hyprwm/Hyprland
Source0: https://github.com/hyprwm/Hyprland/releases/download/v0.57.2/source-v0.57.2.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: gcc-c++
BuildRequires: pkgconfig(aquamarine) >= 0.15.0
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(egl)
BuildRequires: pkgconfig(gbm)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(glesv2)
BuildRequires: pkgconfig(gtest)
BuildRequires: pkgconfig(hyprcursor) >= 0.1.7
BuildRequires: pkgconfig(hyprgraphics) >= 0.5.1
BuildRequires: pkgconfig(hyprland-protocols) >= 0.8.0
BuildRequires: pkgconfig(hyprlang) >= 0.6.7
BuildRequires: pkgconfig(hyprutils) >= 0.14.3
BuildRequires: pkgconfig(hyprwire)
BuildRequires: pkgconfig(lcms2)
BuildRequires: pkgconfig(libcanberra)
BuildRequires: pkgconfig(libdrm)
BuildRequires: pkgconfig(libeis-1.0)
BuildRequires: pkgconfig(libinput) >= 1.29
BuildRequires: pkgconfig(lua) >= 5.5
BuildRequires: pkgconfig(muparser)
BuildRequires: pkgconfig(pango)
BuildRequires: pkgconfig(pangocairo)
BuildRequires: pkgconfig(pixman-1)
BuildRequires: pkgconfig(re2)
BuildRequires: pkgconfig(readline)
BuildRequires: pkgconfig(tomlplusplus)
BuildRequires: pkgconfig(uuid)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-protocols) >= 1.49
BuildRequires: pkgconfig(wayland-server) >= 1.22.91
BuildRequires: pkgconfig(xcb)
BuildRequires: pkgconfig(xcb-composite)
BuildRequires: pkgconfig(xcb-errors)
BuildRequires: pkgconfig(xcb-icccm)
BuildRequires: pkgconfig(xcb-render)
BuildRequires: pkgconfig(xcb-res)
BuildRequires: pkgconfig(xcb-xfixes)
BuildRequires: pkgconfig(xcursor)
BuildRequires: pkgconfig(xkbcommon) >= 1.11.0
BuildRequires: glslang-devel
BuildRequires: hyprwayland-scanner
BuildRequires: glaze
BuildRequires: python3
%endif

%description
Hyprland is a dynamic tiling Wayland compositor with animations,
rounded corners and a plugin system.

%prep
%oreon_sha256
%autosetup -n hyprland-source -p1

%build
%oreon_cmake \
  -DCMAKE_SKIP_RPATH=ON
%oreon_cmake_build

%install
%oreon_cmake_install
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license LICENSE
