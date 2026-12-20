# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash aad9e240fdffbe85e390f46ee0a567e251baea5c29c3d8690260388683dc8d0a
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gexiv2
Version: 0.16.2
Release: 1%{?dist}
Summary: A GObject-based Exiv2 wrapper
License: GPL-2.0-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/gexiv2/0.16/gexiv2-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: vala
BuildRequires: python3.15
BuildRequires: python3-gobject
BuildRequires: pkgconfig(exiv2) >= 0.28
BuildRequires: pkgconfig(gio-2.0) >= 2.46.0
BuildRequires: pkgconfig(gobject-2.0) >= 2.46.0
BuildRequires: pkgconfig(gobject-introspection-1.0)
%endif

%description
A GObject-based Exiv2 wrapper

%package devel
Summary: A GObject-based Exiv2 wrapper
Requires: gexiv2%{?_isa} = %{version}-%{release}

%description devel
A GObject-based Exiv2 wrapper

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
