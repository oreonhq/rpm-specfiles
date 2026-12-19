# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2524c35f196554ea11aef3bba1cf324759454e1d49f98ac026ace2f6003580e6

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xorg-x11-drv-libinput
Version:        1.5.0
Release:        1%{?dist}
Summary:        Xorg X11 libinput input driver
License:        MIT
URL:            https://www.x.org
Source0:        https://www.x.org/archive/individual/driver/xf86-input-libinput-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  xorgproto
BuildRequires:  xorg-x11-util-macros
BuildRequires:  xorg-x11-server-devel >= 1.14
BuildRequires:  systemd-devel
BuildRequires:  libevdev-devel
BuildRequires:  libinput-devel >= 1.23.0

Requires:       Xorg
Requires:       xserver-abi(ansic-0) >= 4
Requires:       xserver-abi(xinput-24) >= 4
Requires:       xkeyboard-config

%description
A generic input driver for the X.Org X11 X server based on libinput.

%package devel
Summary:        Xorg X11 libinput input driver development package
Requires:       pkgconf

%description devel
X.Org X11 libinput input driver development files.

%prep
%oreon_sha256
%autosetup -p1 -n xf86-input-libinput-%{version}

%build
%configure --disable-static --disable-silent-rules
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
%oreon_autosplit

%oreon_files
%license COPYING

%oreon_files devel

%changelog
%autochangelog
