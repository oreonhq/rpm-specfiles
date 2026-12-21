# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 88c3a3e0a5300532f3d368d5df64838a87f1fb85273f22d41df0a6b8d0ec59c6
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gtk-layer-shell
Version: 0.10.1
Release: 1%{?dist}
Summary: GTK Layer Shell (GTK3 version)
License: LGPL-3.0-or-later AND MIT
URL: https://github.com/wmww/gtk-layer-shell
Source0: https://github.com/wmww/gtk-layer-shell/archive/refs/tags/v%{version}.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: vala
BuildRequires: pkgconfig(gtk+-3.0) >= 3.22.0
BuildRequires: pkgconfig(wayland-client) >= 1.10.0
BuildRequires: pkgconfig(wayland-server) >= 1.10.0
BuildRequires: pkgconfig(wayland-scanner) >= 1.10.0
BuildRequires: pkgconfig(wayland-protocols) >= 1.16
BuildRequires: pkgconfig(gobject-introspection-1.0)
%endif

%description
GTK Layer Shell (GTK3 version)

%package devel
Summary: GTK Layer Shell (GTK3 version)
Requires: gtk-layer-shell%{?_isa} = %{version}-%{release}

%description devel
GTK Layer Shell (GTK3 version)

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson
%oreon_meson_build

%install
%oreon_meson_install
rm -f %{buildroot}%{_libdir}/*.la
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
%oreon_filelist_devel

%files -f %{_builddir}/%{name}.files
%license LICENSE_GPL.txt LICENSE_LGPL.txt LICENSE_MIT.txt

%files devel -f %{_builddir}/%{name}-devel.files
