# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash dc5c2004219842972e01b1dc23b0863c865ddcbb95e396d932948c55d6fc7136
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-maps
Version: 51.3
Release: 1%{?dist}
Summary: Map application for GNOME
License: GPL-2.0-or-later AND CC0-1.0
URL: https://apps.gnome.org/Maps/
Source0: https://download.gnome.org/sources/gnome-maps/51/gnome-maps-%{version}.tar.xz

Requires: dbus
Requires: gdk-pixbuf2
Requires: geoclue
Requires: geocode-glib
Requires: gjs
Requires: gobject-introspection
Requires: gsettings-desktop-schemas
Requires: gtk4
Requires: libadwaita
Requires: libgweather
Requires: libportal
Requires: libshumate
Requires: libsoup3
Requires: rest

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: gsettings-desktop-schemas
BuildRequires: blueprint-compiler
BuildRequires: desktop-file-utils
BuildRequires: appstream
BuildRequires: libsecret
BuildRequires: pkgconfig(geoclue-2.0)
BuildRequires: pkgconfig(geocode-glib-2.0)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gjs-1.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(gweather4)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(libportal)
BuildRequires: pkgconfig(librsvg-2.0)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(rest-1.0)
BuildRequires: pkgconfig(shumate-1.0)
%endif

%description
Maps gives you quick access to maps all across the world. It allows you to find
where you are, search for places and get directions.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson
%oreon_meson_build

%install
%oreon_meson_install
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc NEWS README.md
