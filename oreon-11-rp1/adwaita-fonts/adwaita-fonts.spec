# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash fa104ae2c1b96580d322f563ffe8b2dfca5296b0eca4971efd2d8011405123d2
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: adwaita-fonts
Version: 51.0
Release: 1%{?dist}
Summary: Adwaita Fonts
License: OFL-1.1
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/adwaita-fonts/51/adwaita-fonts-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
%endif

%description
Adwaita Fonts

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
%license LICENSE
