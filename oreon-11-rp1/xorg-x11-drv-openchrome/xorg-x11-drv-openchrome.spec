# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash da2975c6379358de52c1257710c67eb59139a7f0a1cd28d00cc64cc3e1c02f75
%global optflags %{optflags} -fcommon

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xorg-x11-drv-openchrome
Version:        0.6.0
Release:        1%{?dist}
Summary:        Xorg X11 openchrome video driver
License:        MIT
URL:            https://www.x.org
Source0:        https://www.x.org/archive/individual/driver/xf86-video-openchrome-%{version}.tar.bz2

ExclusiveArch:  %{ix86} x86_64

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  xorgproto
BuildRequires:  xorg-x11-server-devel
BuildRequires:  mesa-libGL-devel
BuildRequires:  libdrm-devel >= 2.2
BuildRequires:  libpciaccess-devel >= 0.8.0
BuildRequires:  systemd-devel
BuildRequires:  libX11-devel
BuildRequires:  libXext-devel
BuildRequires:  libXv-devel
BuildRequires:  libXvMC-devel

Requires:       Xorg
Requires:       xserver-abi(ansic-0) >= 4
Requires:       xserver-abi(videodrv-25) >= 2
Requires:       xorg-x11-server-wrapper

%description
X.Org X11 openchrome video driver for VIA/S3G UniChrome chipsets.

%prep
%oreon_sha256
%autosetup -p1 -n xf86-video-openchrome-%{version}

%build
%configure --disable-static --enable-viaregtool --enable-dri
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
rm -f %{buildroot}%{_libdir}/libchromeXvMC*.so
%oreon_filelist

%oreon_files
%license COPYING

%changelog
%autochangelog
