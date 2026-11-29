# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6c20bd16c87aba15869e56444424481f632ac302989a203e8ce4dcc73dea33a5
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-autoar
Version: 0.5.2
Release: 1%{?dist}
Summary: gnome-autoar
License: LGPL2.1+
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/gnome-autoar/0.5/gnome-autoar-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: pkgconfig(gio-2.0) >= 2.35.6
BuildRequires: pkgconfig(glib-2.0) >= 2.35.6
BuildRequires: pkgconfig(gobject-2.0) >= 2.35.6
BuildRequires: pkgconfig(gobject-introspection-1.0) >= 1.30.0
BuildRequires: pkgconfig(libarchive) >= 3.4.0
%endif

%description
gnome-autoar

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
%license COPYING
