# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash aed31ee5ed5ecc6e2226705383e7ad06f7602c1376a295305f376b17af3eb81a

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xorg-x11-drv-vmware
Version:        13.4.0
Release:        1%{?dist}
Summary:        Xorg X11 vmware video driver
License:        MIT
URL:            https://www.x.org
Source0:        https://www.x.org/archive/individual/driver/xf86-video-vmware-%{version}.tar.xz

ExclusiveArch:  %{ix86} x86_64

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  xorgproto
BuildRequires:  xorg-x11-server-devel >= 1.12
BuildRequires:  libdrm-devel >= 2.4.96
BuildRequires:  libpciaccess-devel >= 0.8.0
BuildRequires:  systemd-devel
BuildRequires:  libX11-devel
BuildRequires:  libXext-devel

Requires:       Xorg
Requires:       xserver-abi(ansic-0) >= 4
Requires:       xserver-abi(videodrv-25) >= 2

%description
X.Org X11 vmware video driver.

%prep
%oreon_sha256
%autosetup -p1 -n xf86-video-vmware-%{version}

%build
%configure --disable-static
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
%oreon_filelist

%oreon_files
%license COPYING

%changelog
%autochangelog
