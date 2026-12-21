# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1198a91cdbdcfb232df94e71ef5427617d26029e327be3f860c3b0921c448118
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-menus
Version: 3.38.1
Release: 1%{?dist}
Summary: Desktop menu system and layout configuration for GNOME
License: LGPL-2.0-or-later AND GPL-2.0-or-later
URL: https://gitlab.gnome.org/GNOME/gnome-menus
Source0: https://download.gnome.org/sources/gnome-menus/3.38/gnome-menus-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gio-unix-2.0) >= 2.80.0
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: gawk
%endif

%description
gnome-menus is an implementation of the draft Desktop Menu Specification from freedesktop.org. It contains the libgnome-menu library, the GNOME menu layout configuration files and assorted menu related utilities.

%package devel
Summary: Development files for gnome-menus
Requires: gnome-menus%{?_isa} = %{version}-%{release}

%description devel
The gnome-menus-devel package contains libraries and header files for
developing applications that use gnome-menus.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_configure --disable-static --enable-introspection --enable-debug=no
%oreon_make

%install
%oreon_make_install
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
%license COPYING COPYING.LIB
%doc AUTHORS NEWS

%files devel -f %{_builddir}/%{name}-devel.files
