# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 90f2c95024861d9f4062abedd514084939224e7a49edd468f001af7260ec8e6c
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: power-profiles-daemon
Version: 0.30
Release: 1%{?dist}
Summary: Power profiles handling over D-Bus
License: GPL-3.0-or-later
URL: https://gitlab.freedesktop.org/upower/power-profiles-daemon
Source0: https://gitlab.freedesktop.org/upower/power-profiles-daemon/-/archive/%{version}/power-profiles-daemon-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: bash-completion
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(gudev-1.0) >= 234
BuildRequires: pkgconfig(upower-glib)
BuildRequires: pkgconfig(polkit-gobject-1) >= 0.99
BuildRequires: pkgconfig(systemd)
BuildRequires: pkgconfig(bash-completion)
%endif

Requires: python3-gobject

%description
Power profiles handling over D-Bus

%package devel
Summary: Power profiles handling over D-Bus
Requires: power-profiles-daemon%{?_isa} = %{version}-%{release}

%description devel
Power profiles handling over D-Bus

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dtests=false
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
