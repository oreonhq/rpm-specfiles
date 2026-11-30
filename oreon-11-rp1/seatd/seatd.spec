# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 302564d54d8e28191fadfd734f2675ecb0c9e0615a58011b89ef15dfa4dbaa96
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: seatd
Version: 0.9.3
Release: 1%{?dist}
Summary: Seat management daemon and library
License: MIT
URL: https://git.sr.ht/~kennylevinsen/seatd
Source0: https://git.sr.ht/~kennylevinsen/seatd/archive/%{version}.tar.gz#/seatd-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: scdoc
BuildRequires: pkgconfig(libsystemd)
%endif

%description
seatd is a minimal seat management daemon, and libseat is a library that
gives compositors such as Hyprland access to input and display devices
through seatd or systemd-logind.

%package devel
Summary: Development files for libseat
Requires: seatd%{?_isa} = %{version}-%{release}

%description devel
Headers and pkg-config file for libseat.

%prep
%oreon_sha256
%autosetup -n seatd-%{version} -p1

%build
%oreon_meson -Dlibseat-logind=systemd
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
%license LICENSE

%files devel -f %{_builddir}/%{name}-devel.files
