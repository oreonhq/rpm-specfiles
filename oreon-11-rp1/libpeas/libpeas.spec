# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 589eca89b437006edf3755478df037c740a2a84cfa5d202dbad6095e828e2488
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libpeas
Version: 2.2.1
Release: 1%{?dist}
Summary: libpeas
License: LGPL-2.1-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/libpeas/2.2/libpeas-%{version}.tar.xz

Requires: gjs
Requires: python3-gobject-base

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gettext
BuildRequires: gjs
BuildRequires: python3.15
BuildRequires: python3-gobject
BuildRequires: pkgconfig(glib-2.0) >= 2.86
BuildRequires: pkgconfig(gio-2.0) >= 2.86
BuildRequires: pkgconfig(gmodule-2.0) >= 2.86
BuildRequires: pkgconfig(gobject-2.0) >= 2.86
BuildRequires: pkgconfig(girepository-2.0) >= 2.86
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gjs-1.0) >= 1.77.1
BuildRequires: pkgconfig(python3-embed)
BuildRequires: vala
BuildRequires: pkgconfig(pygobject-3.0)
%endif

%description
libpeas

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dlua51=false -Dvapi=true
%oreon_meson_build

%install
%oreon_meson_install
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license COPYING
