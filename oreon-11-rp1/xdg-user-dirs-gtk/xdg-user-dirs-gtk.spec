# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash be825de7f89175db5ead0cd3744d2761109c70943251a87092259163025520a9
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: xdg-user-dirs-gtk
Version: 0.16
Release: 1%{?dist}
Summary: Gnome integration of xdg-user-dirs
License: GPL-2.0-or-later
URL: https://gitlab.gnome.org/GNOME/xdg-user-dirs-gtk
Source0: https://download.gnome.org/sources/xdg-user-dirs-gtk/0.16/xdg-user-dirs-gtk-0.16.tar.xz

Requires: xdg-user-dirs

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gettext
BuildRequires: desktop-file-utils
BuildRequires: xdg-user-dirs
BuildRequires: pkgconfig(gtk+-3.0)
BuildRequires: pkgconfig(systemd)
%endif

%description
xdg-user-dirs-gtk is a companion to xdg-user-dirs that integrates it into the GNOME desktop and GTK applications. It updates the user directories on login and offers to rename them when the language changes.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson
%oreon_meson_build

%install
%oreon_meson_install
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license COPYING
