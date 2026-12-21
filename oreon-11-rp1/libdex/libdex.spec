# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 04097471d43fa726de39174f550a4a05470c5b063403a84a6fb43238986cba6f
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libdex
Version: 1.2.1
Release: 1%{?dist}
Summary: Dex provides Future-based programming for GLib-based applications
License: LGPL-2.1-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/libdex/1.2/libdex-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: vala
BuildRequires: python3-gobject
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(liburing) >= 0.7
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(sysprof-capture-4)
%endif

%description
Dex provides Future-based programming for GLib-based applications

%package devel
Summary: Dex provides Future-based programming for GLib-based applications
Requires: libdex%{?_isa} = %{version}-%{release}

%description devel
Dex provides Future-based programming for GLib-based applications

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dexamples=false -Dsysprof=true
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
%license COPYING

%files devel -f %{_builddir}/%{name}-devel.files
