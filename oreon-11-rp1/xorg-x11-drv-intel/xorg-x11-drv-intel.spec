# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 28725d1bb1aa2cc594be2ea9cd886cdd3bb349283c1ca3b317c99451cce2c207
%global commit ce811e78882d9f31636351dfe65351f4ded52c74
%global shortcommit ce811e7
%global date 20240506

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xorg-x11-drv-intel
Version:        2.99.917^%{date}git%{shortcommit}
Release:        1%{?dist}
Summary:        Xorg X11 Intel video driver
License:        MIT
URL:            https://www.x.org
Source0:        https://gitlab.freedesktop.org/xorg/driver/xf86-video-intel/-/archive/%{commit}/xf86-video-intel-%{commit}.tar.gz
Patch0:         xorg-x11-drv-intel-meson-xv-dep.patch

ExclusiveArch:  %{ix86} x86_64

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  pkgconf
BuildRequires:  kernel-headers
BuildRequires:  xorgproto
BuildRequires:  xorg-x11-server-devel >= 1.18
BuildRequires:  cairo-devel
BuildRequires:  libpng-devel
BuildRequires:  libdrm-devel >= 2.4.52
BuildRequires:  libpciaccess-devel >= 0.10
BuildRequires:  pixman-devel >= 0.27.1
BuildRequires:  systemd-devel
BuildRequires:  mesa-libGL-devel
BuildRequires:  libX11-devel
BuildRequires:  libXcomposite-devel
BuildRequires:  libXcursor-devel
BuildRequires:  libXdamage-devel
BuildRequires:  libXext-devel
BuildRequires:  libXfixes-devel
BuildRequires:  libXfont2-devel
BuildRequires:  libXinerama-devel
BuildRequires:  libXrandr-devel
BuildRequires:  libXrender-devel
BuildRequires:  libXScrnSaver-devel
BuildRequires:  libXtst-devel
BuildRequires:  libXv-devel
BuildRequires:  libXvMC-devel
BuildRequires:  libXxf86vm-devel
BuildRequires:  libxcb-devel
BuildRequires:  xcb-util-devel

Requires:       Xorg
Requires:       xserver-abi(ansic-0) >= 4
Requires:       xserver-abi(videodrv-25) >= 2

%description
X.Org X11 Intel video driver.

%prep
%oreon_sha256
%autosetup -p1 -n xf86-video-intel-%{commit}

%build
%define _lto_cflags %{nil}
%meson \
  -Dasync-swap=false \
  -Dbacklight-helper=true \
  -Dbacklight=true \
  -Ddefault-accel=sna \
  -Ddefault-dri=3 \
  -Ddri1=false \
  -Ddri2=true \
  -Ddri3=true \
  -Dinternal-debug=no \
  -Dkms=true \
  -Dpresent=true \
  -Dsna=true \
  -Dtearfree=false \
  -Dtools=true \
  -Dums=false \
  -Duse-create2=false \
  -Duxa=true \
  -Dvalgrind=false \
  -Dxaa=true \
  -Dxvmc=true
%meson_build

%install
%meson_install
find %{buildroot} -name '*.la' -delete
rm -f %{buildroot}%{_libdir}/libI*XvMC.so
%oreon_filelist

%oreon_files
%license COPYING

%changelog
%autochangelog
