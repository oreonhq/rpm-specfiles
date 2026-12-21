# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 60d517c1acabe54ae337f64451264fc76730696eaae26b5480fb37166689b5f3
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: totem-pl-parser
Version: 3.26.7
Release: 1%{?dist}
Summary: Totem Playlist Parser library
License: LGPL-2.0-or-later AND (LGPL-2.1-or-later WITH GStreamer-exception-2005)
URL: https://gitlab.gnome.org/GNOME/totem-pl-parser
Source0: https://download.gnome.org/sources/totem-pl-parser/3.26/totem-pl-parser-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: gettext
BuildRequires: gtk-doc
BuildRequires: pkgconfig(libarchive)
BuildRequires: libgcrypt-devel
BuildRequires: uchardet-devel
%endif

%description
A library to parse and save playlists, as well as obtain information
about playlist files.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Denable-gtk-doc=true -Denable-libarchive=yes -Denable-libgcrypt=yes -Dintrospection=true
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
%oreon_filelist_devel

%files -f %{_builddir}/%{name}.files
%license COPYING.LIB
%doc AUTHORS NEWS README.md

%files devel -f %{_builddir}/%{name}-devel.files
