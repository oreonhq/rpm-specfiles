# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f52c8e3d4185a6436dde44f9f2311684c9afa7eb68a5b2a98e3355343ba6f261
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gjs
Version: 1.90.2
Release: 1%{?dist}
Summary: GNOME JavaScript
License: MIT OR LGPL2+
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/gjs/1.90/gjs-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(cairo-gobject)
BuildRequires: pkgconfig(libffi)
BuildRequires: pkgconfig(mozjs-140)
BuildRequires: pkgconfig(sysprof-capture-4)
%endif

%description
GNOME JavaScript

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
