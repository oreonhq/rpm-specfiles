# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7b6cb912bb3a22cfa7dcf005925dcb62883024db0c09099486e7d6851185c9b8
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: rest
Version: 0.10.2
Release: 1%{?dist}
Summary: Library for accessing RESTful web services
License: LGPL-2.1-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/librest/0.10/librest-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: pkgconfig(gi-docgen) >= 2021.6
BuildRequires: pkgconfig(glib-2.0) >= 2.44
BuildRequires: pkgconfig(gobject-2.0) >= 2.44
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: /usr/bin/gi-docgen
%endif

%description
rest makes it easier to call web services that follow REST principles,
with helpers for OAuth and OAuth2 authorization.

%package devel
Summary: Development files for rest
Requires: rest%{?_isa} = %{version}-%{release}

%description devel
Headers, pkg-config file and GObject introspection data for rest.

%prep
%oreon_sha256
%autosetup -n librest-%{version} -p1

%build
%oreon_meson -Dexamples=false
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
