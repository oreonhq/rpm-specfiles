# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2d9a6826d158470449a173871221596da0f83ebdcff98b90c7049089056a37aa
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: geocode-glib
Version: 3.26.4
Release: 1%{?dist}
Summary: Convenience library for geocoding and reverse geocoding
License: LGPL-2.1-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/geocode-glib/3.26/geocode-glib-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gettext
BuildRequires: gtk-doc
BuildRequires: pkgconfig(gio-2.0) >= 2.34
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(json-glib-1.0) >= 0.99.2
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(libsoup-3.0) >= 2.99.2
%endif

%description
geocode-glib turns addresses into coordinates and coordinates back into
addresses using the Nominatim service. This build uses libsoup 3.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dsoup2=false
%oreon_meson_build

%install
%oreon_meson_install
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license COPYING.LIB
