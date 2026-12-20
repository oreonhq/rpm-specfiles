# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash eb3cfccf16d394956ab3f339115aa20b0c736ffbd279daf980a660deb70f985d
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: vte291
Version: 0.84.3
Release: 1%{?dist}
Summary: Virtual TErminal
License: LGPL-3.0-or-later AND GPL-3.0-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/vte/0.84/vte-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: vala
BuildRequires: gcc-c++
BuildRequires: pkgconfig(glib-2.0) >= 2.72.0
BuildRequires: pkgconfig(gio-2.0) >= 2.72.0
BuildRequires: pkgconfig(gobject-2.0)
BuildRequires: pkgconfig(gtk+-3.0) >= 3.24.0
BuildRequires: pkgconfig(gtk4) >= 4.14.0
BuildRequires: pkgconfig(pango) >= 1.22.0
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(cairo-gobject)
BuildRequires: pkgconfig(fribidi) >= 1.0.0
BuildRequires: pkgconfig(gnutls) >= 3.2.7
BuildRequires: pkgconfig(icu-uc) >= 4.8
BuildRequires: pkgconfig(libpcre2-8) >= 10.21
BuildRequires: pkgconfig(liblz4) >= 1.9
BuildRequires: pkgconfig(libsystemd) >= 220
BuildRequires: pkgconfig(fmt) >= 11.0.0
BuildRequires: pkgconfig(gobject-introspection-1.0)
%endif

%description
Virtual TErminal

%package devel
Summary: Virtual TErminal
Requires: vte291%{?_isa} = %{version}-%{release}

%description devel
Virtual TErminal

%prep
%oreon_sha256
%autosetup -n vte-%{version} -p1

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
%license COPYING.CC-BY-4-0 COPYING.GPL3 COPYING.LGPL3 COPYING.README

%files devel -f %{_builddir}/%{name}-devel.files
