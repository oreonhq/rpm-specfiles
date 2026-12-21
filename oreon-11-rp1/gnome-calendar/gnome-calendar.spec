# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 77c290450c40834392cdea2c40451561e98f43d5dae93cd9e915051a6708dc30
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-calendar
Version: 51.0
Release: 1%{?dist}
Summary: Simple and beautiful calendar application designed to fit GNOME
License: GPL-3.0-or-later AND CC0-1.0
URL: https://apps.gnome.org/Calendar/
Source0: https://download.gnome.org/sources/gnome-calendar/51/gnome-calendar-%{version}.tar.xz

Requires: evolution-data-server
Requires: gsettings-desktop-schemas
Requires: libical-glib

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: blueprint-compiler
BuildRequires: gettext
BuildRequires: pkgconfig(geocode-glib-2.0)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gsettings-desktop-schemas)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(gweather4)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(libecal-2.0)
BuildRequires: pkgconfig(libedataserver-1.2)
BuildRequires: pkgconfig(libgeoclue-2.0)
BuildRequires: pkgconfig(libical-glib)
BuildRequires: pkgconfig(libsoup-3.0)
%endif

%description
GNOME Calendar is a simple and beautiful calendar application designed to
perfectly fit the GNOME desktop. By reusing the components which the GNOME
desktop is built on, Calendar nicely integrates with the GNOME ecosystem.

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
