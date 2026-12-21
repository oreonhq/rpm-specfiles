# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e3a73728cf30f1e542aed3aa4f18a342e09349b97fe01dfaef86e1603e53af3c
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-connections
Version: 51.0
Release: 1%{?dist}
Summary: Remote desktop client for the GNOME desktop environment
License: GPL-3.0-or-later AND CC-BY-SA-3.0 AND CC0-1.0
URL: https://apps.gnome.org/Connections/
Source0: https://download.gnome.org/sources/gnome-connections/51/gnome-connections-%{version}.tar.xz

Requires: hicolor-icon-theme
Requires: freerdp

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: desktop-file-utils
BuildRequires: gettext
BuildRequires: appstream
BuildRequires: vala
BuildRequires: yelp-tools
BuildRequires: pkgconfig(freerdp3)
BuildRequires: pkgconfig(winpr3)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gtk+-3.0)
BuildRequires: pkgconfig(gtk-vnc-2.0)
BuildRequires: pkgconfig(gvncpulse-1.0)
BuildRequires: pkgconfig(libhandy-1)
BuildRequires: pkgconfig(libsecret-1)
BuildRequires: pkgconfig(fuse3)
%endif

%description
Connections is a remote desktop client for the GNOME desktop environment. It
supports the RDP and VNC protocols.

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
%doc README.md NEWS
