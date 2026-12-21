# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 59698b8fdf3db2dae03bb492826168dd9073ff762ccc11e980306aabe97087aa
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libgsf
Version: 1.14.61
Release: 1%{?dist}
Summary: GNOME Structured File library
License: LGPL-2.1-only
URL: https://gitlab.gnome.org/GNOME/libgsf/
Source0: https://download.gnome.org/sources/libgsf/1.14/libgsf-1.14.61.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: patchelf
BuildRequires: bzip2-devel
BuildRequires: gettext
BuildRequires: intltool
BuildRequires: pkgconfig(gdk-pixbuf-2.0)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: zlib-devel
%endif

%description
A library for reading and writing structured files (e.g. MS OLE and Zip).

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%oreon_sha256
%autosetup -n libgsf-1.14.61 -p1

%build
%oreon_configure \
  --disable-gtk-doc \
  --disable-static \
  --enable-introspection=yes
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
%license COPYING
%doc AUTHORS NEWS README

%files devel -f %{_builddir}/%{name}-devel.files
