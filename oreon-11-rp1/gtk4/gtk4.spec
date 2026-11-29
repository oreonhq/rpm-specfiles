# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 05561abc25d1b1400136bf79ab68830cb4b053d1922ae97e551b3f19755bf3cb
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gtk4
Version: 4.24.2
Release: 1%{?dist}
Summary: GTK — The GTK toolkit
License: LGPL-2.1-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/gtk/4.24/gtk-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: pkgconfig(cairo) >= 1.18.2
BuildRequires: pkgconfig(cairo-gobject) >= 1.18.2
BuildRequires: pkgconfig(epoxy) >= 1.4
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(fribidi) >= 1.0.6
BuildRequires: pkgconfig(gdk-pixbuf-2.0) >= 2.30.0
BuildRequires: pkgconfig(gio-2.0) >= 2.89.3
BuildRequires: pkgconfig(glib-2.0) >= 2.89.3
BuildRequires: pkgconfig(gmodule-2.0) >= 2.89.3
BuildRequires: pkgconfig(gobject-2.0) >= 2.89.3
BuildRequires: pkgconfig(graphene-gobject-1.0) >= 1.10.0
BuildRequires: pkgconfig(gstreamer-allocators-1.0) >= 1.28.0
BuildRequires: pkgconfig(gstreamer-gl-1.0) >= 1.28.0
BuildRequires: pkgconfig(gstreamer-play-1.0) >= 1.28.0
BuildRequires: pkgconfig(harfbuzz) >= 8.4.0
BuildRequires: pkgconfig(harfbuzz-subset) >= 8.4.0
BuildRequires: pkgconfig(libdrm)
BuildRequires: pkgconfig(libjpeg)
BuildRequires: pkgconfig(libpng)
BuildRequires: pkgconfig(libtiff-4)
BuildRequires: pkgconfig(pango)
BuildRequires: pkgconfig(pangocairo)
BuildRequires: pkgconfig(pangoft2)
BuildRequires: pkgconfig(vulkan) >= 1.3
BuildRequires: pkgconfig(wayland-client) >= 1.24.0
BuildRequires: pkgconfig(wayland-egl)
BuildRequires: pkgconfig(wayland-protocols) >= 1.48
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xcursor)
BuildRequires: pkgconfig(xdamage)
BuildRequires: pkgconfig(xext)
BuildRequires: pkgconfig(xfixes)
BuildRequires: pkgconfig(xi)
BuildRequires: pkgconfig(xinerama)
BuildRequires: pkgconfig(xkbcommon) >= 0.2.0
BuildRequires: pkgconfig(xrandr) >= 1.5
BuildRequires: pkgconfig(xrender)
BuildRequires: /usr/bin/g-ir-scanner
BuildRequires: /usr/bin/glib-compile-resources
BuildRequires: /usr/bin/glslc
BuildRequires: python3
%endif

%description
GTK — The GTK toolkit

%package devel
Summary: GTK — The GTK toolkit
Requires: gtk4%{?_isa} = %{version}-%{release}

%description devel
GTK — The GTK toolkit

%prep
%oreon_sha256
%autosetup -n gtk-%{version} -p1

%build
%oreon_meson
%oreon_meson_build

%install
%oreon_meson_install
rm -f %{buildroot}%{_libdir}/*.la
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
%oreon_filelist_devel

%files -f %{_builddir}/%{name}.files
%license COPYING

%files devel -f %{_builddir}/%{name}-devel.files
