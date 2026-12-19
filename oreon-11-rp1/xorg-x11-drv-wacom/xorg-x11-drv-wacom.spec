# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash cbc5fccda8994b9314e60da6933d8e5f901e4c3f208dd9fc09a611fe25b71a0d

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xorg-x11-drv-wacom
Version:        1.2.4
Release:        1%{?dist}
Summary:        Xorg X11 wacom input driver
License:        GPL-2.0-or-later
URL:            https://linuxwacom.github.io/
Source0:        https://github.com/linuxwacom/xf86-input-wacom/releases/download/xf86-input-wacom-%{version}/xf86-input-wacom-%{version}.tar.bz2

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  pkgconf
BuildRequires:  xorgproto
BuildRequires:  xorg-x11-server-devel >= 1.13
BuildRequires:  libX11-devel
BuildRequires:  libXext-devel
BuildRequires:  libXi-devel
BuildRequires:  libXrandr-devel
BuildRequires:  libXinerama-devel
BuildRequires:  systemd-devel

Requires:       Xorg
Requires:       xserver-abi(ansic-0) >= 4
Requires:       xserver-abi(xinput-24) >= 4

%description
X.Org X11 wacom input driver for Wacom tablets.

%package devel
Summary:        Xorg X11 wacom input driver development package
Requires:       xorg-x11-server-devel >= 1.7.0
Requires:       pkgconf

%description devel
X.Org X11 wacom input driver development files.

%prep
%oreon_sha256
%autosetup -p1 -n xf86-input-wacom-%{version}

%build
%meson \
  -Dsystemd-unit-dir=%{_unitdir} \
  -Dudev-rules-dir=%{_udevrulesdir} \
  -Dunittests=disabled \
  -Dwacom-gobject=disabled
%meson_build

%install
%meson_install
%oreon_autosplit

%oreon_files
%license GPL

%oreon_files devel
%license GPL

%changelog
%autochangelog
