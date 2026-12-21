# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ad8557ece26793da43d26de565e3d68ce2ee6bfb8d0113b7cc7dfe07f6bfc6b6
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libosinfo
Version: 1.12.0
Release: 1%{?dist}
Summary: A library for managing OS information for virtualization
License: LGPL-2.1-or-later
URL: https://libosinfo.org/
Source0: https://gitlab.com/libosinfo/libosinfo/-/releases/v1.12.0/downloads/libosinfo-1.12.0.tar.xz

Requires: hwdata
Requires: osinfo-db
Requires: osinfo-db-tools

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gtk-doc
BuildRequires: gettext-devel
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: libxml2-devel
BuildRequires: libxslt-devel
BuildRequires: libsoup3-devel
BuildRequires: vala
BuildRequires: perl-podlators
BuildRequires: hwdata
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: osinfo-db
%endif

%description
libosinfo is a GObject based library API for managing information about
operating systems, hypervisors and the (virtual) hardware devices they can
support.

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
export CFLAGS="$CFLAGS -Wno-error=deprecated-declarations"
%oreon_meson -Denable-gtk-doc=true -Denable-tests=false -Denable-introspection=enabled -Denable-vala=enabled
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
%doc AUTHORS ChangeLog NEWS README

%files devel -f %{_builddir}/%{name}-devel.files
