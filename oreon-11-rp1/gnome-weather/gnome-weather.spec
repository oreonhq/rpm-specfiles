# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 57de7578605f91f9ab400551ce7738db7505bc88f42a33c70ce7a70167fdb513
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-weather
Version: 50.0
Release: 1%{?dist}
Summary: A weather application for GNOME
License: GPL-2.0-or-later AND BSD-3-Clause AND CC-BY-3.0 AND CC-BY-SA-3.0
URL: https://apps.gnome.org/Weather/
Source0: https://download.gnome.org/sources/gnome-weather/50/gnome-weather-%{version}.tar.xz
BuildArch: noarch

Requires: gdk-pixbuf2
Requires: geoclue
Requires: gjs
Requires: glib2
Requires: gobject-introspection
Requires: gsettings-desktop-schemas
Requires: gtk4
Requires: libadwaita
Requires: libgweather

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gettext
BuildRequires: python3-devel
BuildRequires: typescript
BuildRequires: pkgconfig(geoclue-2.0)
BuildRequires: pkgconfig(gjs-1.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(gweather4)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: desktop-file-utils
BuildRequires: appstream
%endif

%description
GNOME Weather is a small application that allows you to monitor the current
weather conditions for your city, or anywhere in the world.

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
%license COPYING.md
%doc NEWS data/CREDITS
