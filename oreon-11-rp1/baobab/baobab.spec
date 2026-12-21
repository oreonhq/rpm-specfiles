# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 573c84f15f5f963a440500f6f43412c928ac2335f6b69dcb58f1a1fe5201024b
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: baobab
Version: 50.0
Release: 1%{?dist}
Summary: A graphical directory tree analyzer
License: GPL-2.0-or-later AND CC-BY-SA-3.0 AND CC0-1.0
URL: https://apps.gnome.org/Baobab/
Source0: https://download.gnome.org/sources/baobab/50/baobab-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: desktop-file-utils
BuildRequires: gettext
BuildRequires: itstool
BuildRequires: vala
%endif

%description
Disk Usage Analyzer (baobab) is a graphical, menu-driven viewer that you can
use to view and monitor your disk usage and folder structure. It can scan
either a specific folder or the whole filesystem, and it can also scan remote
folders.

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
