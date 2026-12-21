# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 8b90e9d7fcff43622ed34677f0029cd74b440185f1639af48c439f63bebadc31
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-characters
Version: 51.0
Release: 1%{?dist}
Summary: Character map application
License: BSD-3-Clause AND GPL-2.0-or-later
URL: https://apps.gnome.org/Characters/
Source0: https://download.gnome.org/sources/gnome-characters/51/gnome-characters-%{version}.tar.xz

Requires: gjs
Requires: gnome-desktop
Requires: gtk4
Requires: libadwaita

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: gobject-introspection-devel
BuildRequires: libappstream-glib
BuildRequires: libunistring-devel
BuildRequires: pkgconfig(gjs-1.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: desktop-file-utils
BuildRequires: appstream
%endif

%description
Characters is a simple utility application to find and insert unusual
characters. It allows you to quickly find the character you are looking for by
displaying Unicode character categories and searching by name.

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
%license COPYINGv2
%doc NEWS README.md
