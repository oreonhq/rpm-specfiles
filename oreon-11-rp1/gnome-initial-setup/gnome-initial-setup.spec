# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5883085d341b2ecff6e01cc7cb1ad42f2f3d2cff4c43144b47542c806fd6e682
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-initial-setup
Version: 51.1
Release: 1%{?dist}
Summary: Bootstrapping your OS
License: GPL-2.0-or-later
URL: https://gitlab.gnome.org/GNOME/gnome-initial-setup
Source0: https://download.gnome.org/sources/gnome-initial-setup/51/gnome-initial-setup-%{version}.tar.xz

Requires: gdm
Requires: geoclue
Requires: gnome-desktop
Requires: polkit
Requires: libxkbcommon-utils

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: desktop-file-utils
BuildRequires: gettext
BuildRequires: systemd-rpm-macros
BuildRequires: pkgconfig(accountsservice)
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(gdm)
BuildRequires: pkgconfig(geocode-glib-2.0)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gnome-desktop-4)
BuildRequires: pkgconfig(gsettings-desktop-schemas)
BuildRequires: pkgconfig(gstreamer-1.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(gweather4)
BuildRequires: pkgconfig(ibus-1.0)
BuildRequires: pkgconfig(iso-codes)
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(krb5)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(libgeoclue-2.0)
BuildRequires: pkgconfig(libnma-gtk4)
BuildRequires: pkgconfig(libnm)
BuildRequires: pkgconfig(libsecret-1)
BuildRequires: pkgconfig(pango)
BuildRequires: pkgconfig(polkit-gobject-1)
BuildRequires: pkgconfig(pwquality)
BuildRequires: pkgconfig(webkitgtk-6.0)
BuildRequires: pkgconfig(malcontent-0)
BuildRequires: pkgconfig(malcontent-ui-1)
%endif

%description
GNOME Initial Setup is an application that walks the user through the first
boot configuration of the GNOME desktop: language, keyboard, network, online
accounts, privacy and user creation.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dparental_controls=enabled -Dwebkitgtk=enabled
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
