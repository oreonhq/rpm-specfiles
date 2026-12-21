# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3904d42abb4ea566df0b880e82bf0b9f86386c692f15b318469a4c7be33a887f
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-color-manager
Version: 3.36.2
Release: 1%{?dist}
Summary: Color management tools for GNOME
License: GPL-2.0-or-later
URL: https://gitlab.gnome.org/GNOME/gnome-color-manager
Source0: https://download.gnome.org/sources/gnome-color-manager/3.36/gnome-color-manager-%{version}.tar.xz

Requires: shared-mime-info
Requires: colord

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gtk3-devel
BuildRequires: gettext
BuildRequires: lcms2-devel
BuildRequires: docbook-utils
BuildRequires: colord-devel
BuildRequires: itstool
BuildRequires: libxslt
BuildRequires: docbook-style-xsl
BuildRequires: desktop-file-utils
BuildRequires: pkgconfig(exiv2)
BuildRequires: pkgconfig(libexif)
BuildRequires: pkgconfig(libcanberra-gtk3)
BuildRequires: pkgconfig(libtiff-4)
BuildRequires: pkgconfig(vte-2.91)
%endif

%description
GNOME Color Manager is a session framework that makes it easy to manage,
install and generate color profiles in the GNOME desktop.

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
%doc AUTHORS README
%dir %{_datadir}/gnome-color-manager
%dir %{_datadir}/gnome-color-manager/figures
