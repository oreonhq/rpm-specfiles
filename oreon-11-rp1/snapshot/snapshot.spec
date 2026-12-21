# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3e64fa4cd1a742ae34b6f6d8e6d9614a2d3eab88a1b0071c11ab53617eb214c2
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: snapshot
Version: 51.0
Release: 1%{?dist}
Summary: Take pictures and videos
License: GPL-3.0-or-later AND Apache-2.0 WITH LLVM-exception AND ISC AND MIT AND Unicode-3.0 AND Unicode-DFS-2016 AND Zlib AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (Unlicense OR MIT)
URL: https://apps.gnome.org/Snapshot/
Source0: https://download.gnome.org/sources/snapshot/51/snapshot-%{version}.tar.xz

Requires: gstreamer1-plugins-bad-free
Requires: gstreamer1-plugin-gtk4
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
BuildRequires: desktop-file-utils
BuildRequires: appstream
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(glycin-2)
BuildRequires: pkgconfig(glycin-gtk4-2)
BuildRequires: pkgconfig(gstreamer-1.0)
BuildRequires: pkgconfig(gstreamer-plugins-bad-1.0)
BuildRequires: pkgconfig(gstreamer-video-1.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(libseccomp)
%endif

%description
Snapshot is a camera application for the GNOME desktop to take pictures and
record videos.

%prep
%oreon_sha256
%autosetup -p1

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
%license LICENSE
%doc README.md
