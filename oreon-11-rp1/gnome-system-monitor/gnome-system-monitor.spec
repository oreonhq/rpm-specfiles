# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash acf0a61b02b18d20e29cc36cd275ed48fe5e2beeaac99140b299e659cb6493c6
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-system-monitor
Version: 51.1
Release: 1%{?dist}
Summary: Process and resource monitor
License: GPL-2.0-or-later AND CC-BY-SA-3.0 AND CC0-1.0
URL: https://apps.gnome.org/SystemMonitor/
Source0: https://download.gnome.org/sources/gnome-system-monitor/51/gnome-system-monitor-%{version}.tar.xz

Requires: hicolor-icon-theme
Requires: polkit

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc-c++
BuildRequires: pkgconfig(catch2-with-main)
BuildRequires: pkgconfig(giomm-2.68)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(gtkmm-4.0)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(libgtop-2.0)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(librsvg-2.0)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(polkit-gobject-1)
BuildRequires: desktop-file-utils
BuildRequires: gettext
BuildRequires: itstool
%endif

%description
gnome-system-monitor allows you to view and control the processes running on
your computer, and to monitor system resources such as CPU, memory, disk and
network usage.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson
%oreon_meson_build

%install
%oreon_meson_install
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc NEWS README.md
