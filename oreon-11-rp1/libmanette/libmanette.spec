# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 287cc2fde0de092919366af757d85e7b3a0248eb1b395344726e97955a77d8ae
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libmanette
Version: 0.2.13
Release: 1%{?dist}
Summary: Simple GObject game controller library
License: LGPL-2.1-or-later
URL: https://gitlab.gnome.org/GNOME/libmanette
Source0: https://download.gnome.org/sources/libmanette/0.2/libmanette-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: vala
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gobject-2.0)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gudev-1.0)
BuildRequires: pkgconfig(hidapi-hidraw)
BuildRequires: pkgconfig(libevdev) >= 1.4.5
%endif

%description
libmanette is a small GObject library giving you simple access to game controllers. It supports the standard gamepad mapping and hotplugging through udev.

%package devel
Summary: Development files for libmanette
Requires: libmanette%{?_isa} = %{version}-%{release}

%description devel
The libmanette-devel package contains libraries and header files for
developing applications that use libmanette.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Ddemos=false -Dbuild-tests=false -Dinstall-tests=false -Ddoc=false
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
