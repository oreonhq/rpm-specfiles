# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 730022de934cc366bb12439daf202a7bfff52a028cf4573e457642e25a071315

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xorg-x11-drv-evdev
Version:        2.11.0
Release:        1%{?dist}
Summary:        Xorg X11 evdev input driver
License:        MIT
URL:            https://www.x.org
Source0:        https://www.x.org/archive/individual/driver/xf86-input-evdev-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  kernel-headers
BuildRequires:  xorgproto
BuildRequires:  xorg-x11-util-macros
BuildRequires:  xorg-x11-server-devel >= 1.18
BuildRequires:  systemd-devel
BuildRequires:  mtdev-devel
BuildRequires:  libevdev-devel

Requires:       Xorg
Requires:       xserver-abi(ansic-0) >= 4
Requires:       xserver-abi(xinput-24) >= 4
Requires:       xkeyboard-config

%description
X.Org X11 evdev input driver.

%package devel
Summary:        Xorg X11 evdev input driver development package
Requires:       pkgconf

%description devel
X.Org X11 evdev input driver development files.

%prep
%oreon_sha256
%autosetup -p1 -n xf86-input-evdev-%{version}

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
