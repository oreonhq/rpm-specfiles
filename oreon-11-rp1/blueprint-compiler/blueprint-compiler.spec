# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 231d72efbac931c235ac3e022fe94982095c20d88721d9a8dcf60152f2017e07
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: blueprint-compiler
Version: 0.22.2
Release: 1%{?dist}
Summary: Markup language and compiler for GTK 4 user interface files
License: LGPL-3.0-or-later
URL: https://gitlab.gnome.org/GNOME/blueprint-compiler
Source0: https://download.gnome.org/sources/blueprint-compiler/0.22/blueprint-compiler-%{version}.tar.xz

Requires: python3
Requires: python3-gobject
Requires: gtk4
Requires: libadwaita

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: python3-devel
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: python3-gobject
%endif

%description
Blueprint is a markup language and compiler for GTK 4 user interface files. It compiles .blp files into GtkBuilder XML.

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
