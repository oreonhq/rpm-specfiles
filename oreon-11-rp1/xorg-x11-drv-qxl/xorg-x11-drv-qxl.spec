# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2ad39558db47a8fcc036e290e0b084671e58d43344a57b279abd870c4c67965f

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xorg-x11-drv-qxl
Version:        0.1.6
Release:        1%{?dist}
Summary:        Xorg X11 qxl video driver
License:        MIT
URL:            https://www.x.org
Source0:        https://www.x.org/archive/individual/driver/xf86-video-qxl-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  xorgproto
BuildRequires:  xorg-x11-server-devel >= 1.0.99.901
BuildRequires:  libdrm-devel >= 2.4.46
BuildRequires:  libpciaccess-devel >= 0.10
BuildRequires:  libXfont2-devel
BuildRequires:  systemd-devel
BuildRequires:  spice-protocol >= 0.12.0

Requires:       Xorg
Requires:       xserver-abi(ansic-0) >= 4
Requires:       xserver-abi(videodrv-25) >= 2

%description
X.Org X11 qxl video driver for QEMU/SPICE.

%prep
%oreon_sha256
%autosetup -p1 -n xf86-video-qxl-%{version}

%build
%configure --disable-static --disable-xspice
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
%oreon_filelist

%oreon_files
%license COPYING

%changelog
%autochangelog
