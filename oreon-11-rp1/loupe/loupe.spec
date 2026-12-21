# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 64ae1f9b381227eada39cb659edf29656ff7e42348823391678fcc01cdac01b8
%global source1_hash 237717edc095f4d2d4c51fe5ce7c8e0a4014938cab696ba144a9643de5c6bd7b
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: loupe
Version: 51.2
Release: 1%{?dist}
Summary: Image viewer
License: GPL-3.0-or-later AND ISC AND MIT AND Unicode-3.0 AND Unicode-DFS-2016 AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (BSD-3-Clause OR Apache-2.0) AND (MPL-2.0 OR LGPL-2.1-or-later) AND (Unlicense OR MIT) AND (Zlib OR Apache-2.0 OR MIT)
URL: https://apps.gnome.org/Loupe/
Source0: https://download.gnome.org/sources/loupe/51/loupe-%{version}.tar.xz
Source1: loupe-%{version}-vendor.tar.xz

Requires: dbus
Requires: glycin-loaders >= 1.1
Requires: hicolor-icon-theme

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: cargo
BuildRequires: rust
BuildRequires: gettext
BuildRequires: itstool
BuildRequires: desktop-file-utils
BuildRequires: appstream
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(gweather4)
BuildRequires: pkgconfig(lcms2)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(libseccomp)
%endif

%description
Loupe is the GNOME image viewer. It is a simple, fast viewer for images, with
support for many formats through glycin.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -p1
tar -xf %{SOURCE1}

%build
%oreon_cargo_prep vendor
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
%license COPYING.md
%doc NEWS README.md
