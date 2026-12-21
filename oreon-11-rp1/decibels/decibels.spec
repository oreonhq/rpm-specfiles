# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9a67ba14df23517c849fcfdea764c73a241e59055299b125e98aeab2a7801ad5
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: decibels
Version: 49.6.1
Release: 1%{?dist}
Summary: Play audio files
License: GPL-2.0-or-later AND GPL-3.0-only
URL: https://apps.gnome.org/Decibels/
Source0: https://download.gnome.org/sources/decibels/49/decibels-%{version}.tar.xz
BuildArch: noarch

Requires: hicolor-icon-theme
Requires: gtk4
Requires: libadwaita
Requires: gjs
Requires: gstreamer1-plugins-bad-free-libs
Recommends: gstreamer1-plugins-good
Recommends: gstreamer1-plugins-bad-free

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: appstream
BuildRequires: desktop-file-utils
BuildRequires: blueprint-compiler
BuildRequires: typescript
BuildRequires: pkgconfig(gjs-1.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: gettext
%endif

%description
Decibels is a simple audio player for the GNOME desktop.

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
%doc README.md NEWS
