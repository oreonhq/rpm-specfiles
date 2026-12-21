# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6918222ef2e823ee06b8b63493e9c16317f01b8fb52148dfaaebde14443b4ebe
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: showtime
Version: 50.1.1
Release: 1%{?dist}
Summary: Watch without distraction
License: GPL-3.0-or-later
URL: https://apps.gnome.org/Showtime/
Source0: https://download.gnome.org/sources/showtime/50/showtime-%{version}.tar.xz
BuildArch: noarch

Requires: gtk4
Requires: libadwaita
Requires: python3
Requires: hicolor-icon-theme
Requires: gstreamer1-plugins-base
Requires: gstreamer1-plugin-gtk4
Recommends: gstreamer1-plugins-good
Recommends: gstreamer1-plugins-bad-free

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: blueprint-compiler >= 0.17
BuildRequires: desktop-file-utils
BuildRequires: gettext
BuildRequires: appstream
BuildRequires: python3-devel
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(libadwaita-1)
%endif

%description
Showtime is a video player for the GNOME desktop that plays video files with
simple, clean controls.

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
%doc README.md
