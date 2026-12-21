# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ec228b305091b649c16c690e102aa1d66fc10e9834888d51e411913c82c1430d
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: xdg-desktop-portal-gnome
Version: 51.0
Release: 1%{?dist}
Summary: Backend implementation of xdg-desktop-portal for GNOME
License: LGPL-2.1-or-later
URL: https://gitlab.gnome.org/GNOME/xdg-desktop-portal-gnome
Source0: https://download.gnome.org/sources/xdg-desktop-portal-gnome/51/xdg-desktop-portal-gnome-%{version}.tar.xz

Requires: dbus
Requires: xdg-desktop-portal >= 1.21.1
Requires: gnome-keyring

Provides: bundled(libgxdp)

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gettext
BuildRequires: desktop-file-utils
BuildRequires: systemd-rpm-macros
BuildRequires: wayland-devel
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(glib-2.0) >= 2.76
BuildRequires: pkgconfig(gnome-bg-4)
BuildRequires: pkgconfig(gnome-desktop-4)
BuildRequires: pkgconfig(gsettings-desktop-schemas) >= 47
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(gtk4-unix-print)
BuildRequires: pkgconfig(gtk4-wayland)
BuildRequires: pkgconfig(gtk4-x11)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(systemd) >= 242
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xdg-desktop-portal) >= 1.21.1
%endif

%description
A backend implementation for xdg-desktop-portal that is using various pieces of GNOME infrastructure, such as the org.gnome.Shell.Screenshot or org.gnome.SessionManager D-Bus interfaces.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dsystemduserunitdir=%{_userunitdir}
%oreon_meson_build

%install
%oreon_meson_install
%oreon_filelist

%post
%systemd_user_post %{name}.service

%preun
%systemd_user_preun %{name}.service

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc NEWS README.md
