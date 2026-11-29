# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1e2419a5f21d26c324b28ae1c00e29e9175e8b596fff385a04c2172b36652226
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gsettings-desktop-schemas
Version: 51.0
Release: 1%{?dist}
Summary: Shared GSettings schemas for the desktop
License: LGPL-2.1-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/gsettings-desktop-schemas/51/gsettings-desktop-schemas-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gettext
BuildRequires: /usr/bin/glib-mkenums
BuildRequires: pkgconfig(gobject-introspection-1.0)
%endif

%description
GSettings schemas shared by desktop components and applications.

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
