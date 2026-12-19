# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e82ad38e64326b733cc5b892d56f6eb63b07e8920f5ebf05864af080b2c32bfd

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xorg-x11-drv-nouveau
Version:        1.0.18
Release:        1%{?dist}
Summary:        Xorg X11 nouveau video driver for NVIDIA graphics chipsets
License:        MIT
URL:            https://www.x.org
Source0:        https://www.x.org/archive/individual/driver/xf86-video-nouveau-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  xorgproto
BuildRequires:  xorg-x11-server-devel >= 1.8
BuildRequires:  mesa-libGL-devel
BuildRequires:  libdrm-devel >= 2.4.60
BuildRequires:  libpciaccess-devel >= 0.10
BuildRequires:  systemd-devel

Requires:       Xorg
Requires:       xserver-abi(ansic-0) >= 4
Requires:       xserver-abi(videodrv-25) >= 2
Requires:       libdrm >= 2.4.60

%description
X.Org X11 nouveau video driver for NVIDIA graphics chipsets.

%prep
%oreon_sha256
%autosetup -p1 -n xf86-video-nouveau-%{version}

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
