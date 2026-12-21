# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b466c6660155521ba8135339c6df080a0e071a46f9911b99172b21f9e2dfd808
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-logs
Version: 50.0
Release: 1%{?dist}
Summary: Log viewer for the systemd journal
License: GPL-3.0-or-later AND CC0-1.0 AND CC-BY-3.0
URL: https://apps.gnome.org/Logs/
Source0: https://download.gnome.org/sources/gnome-logs/50/gnome-logs-%{version}.tar.xz

Requires: gsettings-desktop-schemas

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: desktop-file-utils
BuildRequires: docbook-dtds
BuildRequires: docbook-style-xsl
BuildRequires: itstool
BuildRequires: libxslt
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: gettext
%endif

%description
GNOME Logs is a log viewer for the systemd journal.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dman=true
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
%doc AUTHORS NEWS README
