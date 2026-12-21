# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash c24e9439a04d70bcfae349ca134c7005435fe2b6f452114df878bff0b89bbffe
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-disk-utility
Version: 46.1
Release: 1%{?dist}
Summary: Disk management application
License: GPL-2.0-or-later AND CC0-1.0
URL: https://apps.gnome.org/DiskUtility/
Source0: https://download.gnome.org/sources/gnome-disk-utility/46/gnome-disk-utility-%{version}.tar.xz

Requires: udisks2
Requires: libhandy

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: pkgconfig(dvdread)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(gmodule-2.0)
BuildRequires: pkgconfig(gtk+-3.0)
BuildRequires: pkgconfig(libcanberra-gtk3)
BuildRequires: pkgconfig(libhandy-1)
BuildRequires: pkgconfig(liblzma)
BuildRequires: pkgconfig(libnotify)
BuildRequires: pkgconfig(libsecret-1)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(pwquality)
BuildRequires: pkgconfig(udisks2)
BuildRequires: gettext
BuildRequires: libxslt
BuildRequires: docbook-style-xsl
%endif

%description
This package contains the Disks application (gnome-disks), a tool to manage
storage devices: partitioning, formatting, SMART status, benchmarking and
writing or mounting disk images.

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
%doc AUTHORS NEWS README.md
