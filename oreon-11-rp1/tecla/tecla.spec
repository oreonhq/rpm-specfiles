# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ddf1a8555044171d0d84b580d6d541c3c621ae77996f6bc5edde598de2f8625b
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: tecla
Version: 51.0
Release: 1%{?dist}
Summary: Keyboard layout viewer
License: GPL-2.0-or-later
URL: https://gitlab.gnome.org/GNOME/tecla
Source0: https://download.gnome.org/sources/tecla/51/tecla-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gettext
BuildRequires: desktop-file-utils
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(gtk4-wayland)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(xkbcommon)
%endif

%description
Tecla is a keyboard layout viewer for GNOME that shows the layout and symbols of the selected input source.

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
