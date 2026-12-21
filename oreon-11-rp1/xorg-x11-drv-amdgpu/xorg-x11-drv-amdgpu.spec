# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7653cead024a6820ed1139958503278d78b4b3f80befcacf54ce87a5199b0ce2

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xorg-x11-drv-amdgpu
Version:        25.0.0
Release:        1%{?dist}
Summary:        AMD GPU video driver
License:        MIT
URL:            https://www.x.org
Source0:        https://www.x.org/archive/individual/driver/xf86-video-amdgpu-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  pkgconf
BuildRequires:  kernel-headers
BuildRequires:  xorgproto
BuildRequires:  xorg-x11-util-macros
BuildRequires:  xorg-x11-server-devel >= 1.18
BuildRequires:  mesa-libGL-devel
BuildRequires:  mesa-libgbm-devel
BuildRequires:  libdrm-devel >= 2.4.121
BuildRequires:  systemd-devel

Requires:       Xorg
Requires:       xserver-abi(ansic-0) >= 4
Requires:       xserver-abi(videodrv-25) >= 2
Requires:       libdrm >= 2.4.121

%description
X.Org X11 AMDGPU video driver.

%prep
%oreon_sha256
%autosetup -p1 -n xf86-video-amdgpu-%{version}

%build
%meson \
  -Dglamor=enabled \
  -Dudev=enabled
%meson_build

%install
%meson_install
%oreon_filelist

%oreon_files
%license COPYING

%changelog
%autochangelog
