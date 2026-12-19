# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash c8c8bb56d3f6227c97e59c3a3c85a25133584ceb82ab5bc05a902a743ab7bf6d

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xorg-x11-drv-ati
Version:        22.0.0
Release:        1%{?dist}
Summary:        Xorg X11 ati video driver
License:        MIT
URL:            https://www.x.org
Source0:        https://www.x.org/archive/individual/driver/xf86-video-ati-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  kernel-headers
BuildRequires:  xorgproto
BuildRequires:  xorg-x11-server-devel >= 1.16
BuildRequires:  libpciaccess-devel >= 0.8.0
BuildRequires:  mesa-libGL-devel
BuildRequires:  mesa-libgbm-devel
BuildRequires:  libdrm-devel >= 2.4.89
BuildRequires:  systemd-devel

Requires:       Xorg
Requires:       xserver-abi(ansic-0) >= 4
Requires:       xserver-abi(videodrv-25) >= 2
Requires:       libdrm >= 2.4.89

%description
X.Org X11 ati video driver.

%prep
%oreon_sha256
%autosetup -p1 -n xf86-video-ati-%{version}

%build
%configure --disable-static --enable-glamor --enable-udev
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
%oreon_filelist

%oreon_files
%license COPYING

%changelog
%autochangelog
