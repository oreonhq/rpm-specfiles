# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b1bf56239269d101a6391ad4553c910eff9cc6170b803916405477ef60a66c84
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libadwaita
Version: 1.10.0
Release: 1%{?dist}
Summary: Building blocks for modern GNOME applications
License: LGPL-2.1-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/libadwaita/1.10/libadwaita-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: sassc
BuildRequires: vala
BuildRequires: desktop-file-utils
BuildRequires: appstream
BuildRequires: pkgconfig(glib-2.0) >= 2.89.3
BuildRequires: pkgconfig(gio-2.0) >= 2.89.3
BuildRequires: pkgconfig(gtk4) >= 4.23.1
BuildRequires: pkgconfig(fribidi)
BuildRequires: pkgconfig(gobject-introspection-1.0)
%endif

%description
Building blocks for modern GNOME applications

%package devel
Summary: Building blocks for modern GNOME applications
Requires: libadwaita%{?_isa} = %{version}-%{release}

%description devel
Building blocks for modern GNOME applications

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dexamples=false -Ddocumentation=false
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
