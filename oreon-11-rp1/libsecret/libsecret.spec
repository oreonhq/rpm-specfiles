# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 142948339c5b971d8f6a8c7099521f6fd319b6fe73d2694b4e6d3310ed28b6e6
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libsecret
Version: 0.21.8.2
Release: 1%{?dist}
Summary: A [GObject]-based library for storing and receiving secrets. libsecret provides
License: LGPL-2.1-or-later AND GPL-2.0-or-later AND Apache-2.0
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/libsecret/0.21/libsecret-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: vala
BuildRequires: docbook-style-xsl
BuildRequires: python3-devel
BuildRequires: pkgconfig(bash-completion) >= 2.12
BuildRequires: pkgconfig(gi-docgen) >= 2021.7
BuildRequires: pkgconfig(gio-2.0) >= 2.44
BuildRequires: pkgconfig(gio-unix-2.0) >= 2.44
BuildRequires: pkgconfig(glib-2.0) >= 2.44
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(libgcrypt) >= 1.2.2
BuildRequires: /usr/bin/dbus-run-session
BuildRequires: /usr/bin/gi-docgen
BuildRequires: /usr/bin/xsltproc
%endif

%description
A [GObject]-based library for storing and receiving secrets. libsecret provides

%package devel
Summary: A [GObject]-based library for storing and receiving secrets. libsecret provides
Requires: libsecret%{?_isa} = %{version}-%{release}

%description devel
A [GObject]-based library for storing and receiving secrets. libsecret provides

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
%license COPYING

%files devel -f %{_builddir}/%{name}-devel.files
