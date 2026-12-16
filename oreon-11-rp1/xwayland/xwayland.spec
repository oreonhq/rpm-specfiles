# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7311b4bcda22cfc19cb99680eb1c35cfc1ea885981310639f0429fe2948c122e

Name: xwayland
Version: 24.1.15
Release: 1%{?dist}
Summary: X server running as a Wayland client
License: MIT
URL: https://www.x.org
Source0: https://www.x.org/releases/individual/xserver/xwayland-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: xorg-x11-util-macros
BuildRequires: font-util-devel
BuildRequires: pkgconfig(libxcvt)
BuildRequires: pkgconfig(libdrm)
BuildRequires: pkgconfig(gbm)
BuildRequires: pkgconfig(dri)
BuildRequires: pkgconfig(epoxy)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-protocols)
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xau)
BuildRequires: pkgconfig(xdmcp)
BuildRequires: pkgconfig(xfont2)
BuildRequires: pkgconfig(xkbfile)
BuildRequires: pkgconfig(xshmfence)
BuildRequires: pkgconfig(pixman-1)
BuildRequires: pkgconfig(nettle)
BuildRequires: pkgconfig(libtirpc)
BuildRequires: pkgconfig(libei-1.0)
BuildRequires: pkgconfig(liboeffis-1.0)
BuildRequires: pkgconfig(xext)
BuildRequires: pkgconfig(xfixes)
BuildRequires: pkgconfig(xi)
BuildRequires: pkgconfig(xdamage)
BuildRequires: pkgconfig(xpresent)
BuildRequires: pkgconfig(xorg-macros)
BuildRequires: pkgconfig(presentproto)
BuildRequires: pkgconfig(xproto)
BuildRequires: pkgconfig(xtrans)
BuildRequires: pkgconfig(xkbcommon)
Requires: xkbcomp

%description
Xwayland is an X server that runs as a Wayland client.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%prep
%oreon_sha256
%autosetup -n xwayland-%{version} -p1

%build
%meson -Dxcsecurity=true -Dserverconfigdir=%{_libdir}/xwayland
%meson_build

%install
%meson_install
rm -f %{buildroot}%{_mandir}/man1/Xserver.1*

%files
%license COPYING
%{_bindir}/Xwayland
%{_datadir}/applications/org.freedesktop.Xwayland.desktop
%{_mandir}/man1/Xwayland.1*
%{_libdir}/xwayland/protocol.txt

%files devel
%{_libdir}/pkgconfig/xwayland.pc

%changelog
%autochangelog
