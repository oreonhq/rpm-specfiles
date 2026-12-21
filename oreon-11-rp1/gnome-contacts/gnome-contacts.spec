# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash c8b60752f65a966e0a2c0cbf7c1e1607ee3b4a49318b50b19bdad2ab7fc6706d
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-contacts
Version: 51.0
Release: 1%{?dist}
Summary: Contacts manager for GNOME
License: GPL-2.0-or-later AND CC0-1.0 AND CC-BY-SA-4.0
URL: https://apps.gnome.org/Contacts/
Source0: https://download.gnome.org/sources/gnome-contacts/51/gnome-contacts-%{version}.tar.xz

Requires: hicolor-icon-theme
Requires: gstreamer1-plugin-gtk4
Requires: pipewire-gstreamer

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: docbook-dtds
BuildRequires: docbook-style-xsl
BuildRequires: gettext
BuildRequires: vala
BuildRequires: blueprint-compiler
BuildRequires: appstream
BuildRequires: libxslt
BuildRequires: pkgconfig(folks)
BuildRequires: pkgconfig(folks-eds)
BuildRequires: pkgconfig(gee-0.8)
BuildRequires: pkgconfig(goa-1.0)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gstreamer-1.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(libportal-gtk4)
BuildRequires: pkgconfig(libqrencode)
BuildRequires: pkgconfig(glycin-gtk4-2)
%endif

%description
gnome-contacts is a standalone contacts manager for GNOME desktop. It keeps
your contacts in sync with online accounts and Evolution Data Server.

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
%doc README.md
