# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f2e13b816eccca84d3986fc4cd7fd64234fdd2a2d13b45f76e6ccde30a257473

Name: xdg-desktop-portal
Version: 1.22.2
Release: 1%{?dist}
Summary: Desktop integration portal for sandboxed applications
License: LGPL-2.1-or-later
URL: https://github.com/flatpak/xdg-desktop-portal
Source0: https://github.com/flatpak/xdg-desktop-portal/releases/download/%{version}/xdg-desktop-portal-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: gettext
BuildRequires: python3
BuildRequires: python3-docutils
BuildRequires: python-dbus
BuildRequires: python3-gobject
BuildRequires: python3-dbusmock
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(fuse3)
BuildRequires: pkgconfig(gdk-pixbuf-2.0)
BuildRequires: pkgconfig(libgeoclue-2.0)
BuildRequires: pkgconfig(libportal)
BuildRequires: pkgconfig(libpipewire-0.3)
BuildRequires: pkgconfig(gstreamer-plugins-base-1.0)
BuildRequires: pkgconfig(gstreamer-pbutils-1.0)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(gudev-1.0)
BuildRequires: pkgconfig(flatpak)
BuildRequires: pkgconfig(umockdev-1.0)
BuildRequires: bubblewrap
BuildRequires: dbus-daemon
BuildRequires: python3-pytest
BuildRequires: gstreamer1-plugins-good
Requires: bubblewrap

%description
xdg-desktop-portal exposes desktop integration portals for sandboxed
applications through D-Bus.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%prep
%oreon_sha256
%autosetup -n xdg-desktop-portal-%{version} -p1

%build
%meson -Dtests=disabled -Ddocumentation=disabled
%meson_build

%install
%meson_install
%oreon_autosplit

%oreon_files
%license COPYING
%doc NEWS.md README.md

%oreon_files devel

%changelog
%autochangelog
