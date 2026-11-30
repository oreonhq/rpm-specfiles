# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5628c87b984259ad927bacd8a42958319c36bdf4b065887803c9d820fb80f357
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: xcb-util-errors
Version: 1.0.1
Release: 1%{?dist}
Summary: XCB utility library for readable X11 error messages
License: MIT
URL: https://gitlab.freedesktop.org/xorg/lib/libxcb-errors/-/issues
Source0: https://xorg.freedesktop.org/archive/individual/lib/xcb-util-errors-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: patchelf
BuildRequires: m4
BuildRequires: python3
BuildRequires: pkgconfig(xcb) >= 1.4
BuildRequires: pkgconfig(xcb-proto)
%endif

%description
xcb-util-errors turns X11 error codes, major and minor opcodes and event
numbers into human-readable strings.

%package devel
Summary: Development files for xcb-util-errors
Requires: xcb-util-errors%{?_isa} = %{version}-%{release}

%description devel
Headers, pkg-config file and CMake files for xcb-util-errors.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_configure \
  --disable-static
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

%files devel -f %{_builddir}/%{name}-devel.files
