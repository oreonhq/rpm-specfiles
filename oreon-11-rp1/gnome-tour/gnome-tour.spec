# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6ce1187031a365bf226a0cd146f17b4773e7ed450883f7cd502f5ecf432b5325
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-tour
Version: 50.0
Release: 1%{?dist}
Summary: GNOME Tour and Greeter
License: (Apache-2.0 OR MIT) AND CC-BY-SA-3.0 AND GPL-3.0-or-later AND MIT AND (MIT OR Apache-2.0) AND Unicode-3.0
URL: https://gitlab.gnome.org/GNOME/gnome-tour
Source0: https://download.gnome.org/sources/gnome-tour/50/gnome-tour-%{version}.tar.xz

Requires: hicolor-icon-theme

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: cargo
BuildRequires: rust
BuildRequires: gettext
BuildRequires: desktop-file-utils
BuildRequires: appstream
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gdk-pixbuf-2.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(libadwaita-1)
%endif

%description
GNOME Tour is a guided tour and greeter for the GNOME desktop, shown after a
new installation.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_cargo_prep vendor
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
%doc NEWS README.md
