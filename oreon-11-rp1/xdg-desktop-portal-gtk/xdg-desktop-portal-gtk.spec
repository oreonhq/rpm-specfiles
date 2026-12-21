# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 47a3743d2419a8601e691db37e85bb5fac5ae4b26842177065cd5f22ada23b37
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: xdg-desktop-portal-gtk
Version: 1.15.3
Release: 1%{?dist}
Summary: Backend implementation of xdg-desktop-portal for GTK
License: LGPL-2.1-or-later
URL: https://github.com/flatpak/xdg-desktop-portal-gtk
Source0: https://github.com/flatpak/xdg-desktop-portal-gtk/releases/download/1.15.3/xdg-desktop-portal-gtk-1.15.3.tar.xz

Requires: dbus
Requires: gsettings-desktop-schemas
Requires: xdg-desktop-portal >= 1.21.1

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gettext
BuildRequires: systemd-rpm-macros
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(glib-2.0) >= 2.44
BuildRequires: pkgconfig(gsettings-desktop-schemas)
BuildRequires: pkgconfig(gtk+-3.0) >= 3.14
BuildRequires: pkgconfig(gtk+-unix-print-3.0)
BuildRequires: pkgconfig(gtk+-x11-3.0)
BuildRequires: pkgconfig(gtk+-wayland-3.0)
BuildRequires: pkgconfig(xdg-desktop-portal) >= 1.14.0
%endif

%description
A backend implementation for xdg-desktop-portal that is using GTK and various pieces of GNOME infrastructure, such as the file chooser, print and application chooser dialogs.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dappchooser=enabled -Dsettings=enabled -Dlockdown=disabled -Dwallpaper=disabled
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
