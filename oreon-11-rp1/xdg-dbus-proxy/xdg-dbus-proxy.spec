# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5450dda586ec3bb3ca709d311e845487883faa3b09cf562608d7e84f4311dced

Name: xdg-dbus-proxy
Version: 0.1.9
Release: 1%{?dist}
Summary: Filtering proxy for D-Bus connections
License: LGPL-2.1-or-later
URL: https://github.com/flatpak/xdg-dbus-proxy
Source0: https://github.com/flatpak/xdg-dbus-proxy/releases/download/%{version}/xdg-dbus-proxy-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: docbook-style-xsl
BuildRequires: libxslt
BuildRequires: dbus-daemon

%description
xdg-dbus-proxy is a filtering proxy for D-Bus connections, used by Flatpak
and other sandboxes.

%prep
%oreon_sha256
%autosetup -n xdg-dbus-proxy-%{version} -p1

%build
%meson
%meson_build

%install
%meson_install

%check
%meson_test

%files
%license COPYING
%{_bindir}/xdg-dbus-proxy
%{_mandir}/man1/xdg-dbus-proxy.1*

%changelog
%autochangelog
