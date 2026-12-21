# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9ec1900cc51409c2067c07c828c10be06fe3bf68d2999bb72d7d5ed325ed9bbc
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-online-accounts
Version: 3.58.1
Release: 1%{?dist}
Summary: GNOME Online Accounts
License: GPL-3.0-or-later AND LGPL-2.0-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/gnome-online-accounts/3.58/gnome-online-accounts-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: vala
BuildRequires: libxslt
BuildRequires: docbook-style-xsl
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gcr-4) >= 4.1.0
BuildRequires: pkgconfig(gtk4) >= 4.15.2
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(krb5)
BuildRequires: pkgconfig(libadwaita-1) >= 1.6
BuildRequires: pkgconfig(libkeyutils)
BuildRequires: pkgconfig(libsecret-1)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(rest-1.0) >= 0.9.0
BuildRequires: pkgconfig(gobject-introspection-1.0)

%description
GNOME Online Accounts

%package devel
Summary: GNOME Online Accounts
Requires: gnome-online-accounts%{?_isa} = %{version}-%{release}
Provides: pkgconfig(goa-1.0) = %{version}

%description devel
GNOME Online Accounts

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Ddocumentation=false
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

%changelog
%autochangelog
