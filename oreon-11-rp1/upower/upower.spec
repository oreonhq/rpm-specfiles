# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d900f175e39fbc0dfd8632f7c70606e10f79903ee4171d199aa777dfa3a396e2
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: upower
Version: 1.91.5
Release: 1%{?dist}
Summary: Power management service
License: GPL-2.0-or-later
URL: https://upower.freedesktop.org
Source0: https://gitlab.freedesktop.org/upower/upower/-/archive/v%{version}/upower-v%{version}.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: gtk-doc
BuildRequires: docbook-style-xsl
BuildRequires: pkgconfig(gio-2.0) >= 2.76
BuildRequires: pkgconfig(gio-unix-2.0) >= 2.76
BuildRequires: pkgconfig(glib-2.0) >= 2.76
BuildRequires: pkgconfig(gobject-2.0) >= 2.76
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gudev-1.0) >= 238
BuildRequires: pkgconfig(polkit-gobject-1) >= 0.103
BuildRequires: pkgconfig(systemd)
BuildRequires: pkgconfig(udev)
BuildRequires: /usr/bin/xsltproc
BuildRequires: python3
%endif

%description
UPower is a D-Bus service that enumerates power sources such as batteries
and AC adapters, and reports their state to desktop environments.

%package devel
Summary: Development files for upower
Requires: upower%{?_isa} = %{version}-%{release}

%description devel
Headers, pkg-config file and GObject introspection data for libupower-glib.

%prep
%oreon_sha256
%autosetup -n upower-v%{version} -p1

%build
%oreon_meson -Didevice=disabled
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
