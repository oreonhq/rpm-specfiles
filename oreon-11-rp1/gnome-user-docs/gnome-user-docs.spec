# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 07e541796e5aed29ab38f22edc4e085f78025f6c14f75c8764726dbdffaa97a1
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-user-docs
Version: 51.2
Release: 1%{?dist}
Summary: GNOME User Documentation
License: CC-BY-SA-3.0
URL: https://gitlab.gnome.org/GNOME/gnome-user-docs
Source0: https://download.gnome.org/sources/gnome-user-docs/51/gnome-user-docs-%{version}.tar.xz
BuildArch: noarch

Requires: yelp

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gettext
BuildRequires: itstool
BuildRequires: pkgconfig
BuildRequires: yelp-tools
%endif

%description
This package contains end-user documentation for the GNOME desktop
environment.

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
%doc NEWS README.md
