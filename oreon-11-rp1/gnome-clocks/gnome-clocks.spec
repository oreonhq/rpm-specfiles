# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4bdf9c0481a83037da1d0fa26d2c2c6a80cb736458fd18fde14acaf7924874c6
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-clocks
Version: 51.0
Release: 1%{?dist}
Summary: Clock application designed for GNOME
License: GPL-2.0-or-later AND CC-BY-SA-3.0 AND CC0-1.0
URL: https://apps.gnome.org/Clocks/
Source0: https://download.gnome.org/sources/gnome-clocks/51/gnome-clocks-%{version}.tar.xz

Requires: geoclue

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: itstool
BuildRequires: appstream
BuildRequires: vala
BuildRequires: pkgconfig(geocode-glib-2.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gnome-desktop-4)
BuildRequires: pkgconfig(gobject-2.0)
BuildRequires: pkgconfig(gsound)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(gweather4)
BuildRequires: pkgconfig(libgeoclue-2.0)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: gstreamer1-plugins-base
BuildRequires: gstreamer1-plugins-good
%endif

%description
GNOME Clocks is a simple clocks application designed for GNOME. It includes
world clocks, alarms, a stopwatch and a timer.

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
%license LICENSE.md
%doc AUTHORS.md NEWS README.md
