# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f8097938eee51ef82db73ff884f5b0780c251ef1a3c3ea28da0c19d2408013db
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: hyprutils
Version: 0.14.4
Release: 1%{?dist}
Summary: Small C++ library for utilities used across the Hypr ecosystem
License: BSD-3-Clause
URL: https://github.com/hyprwm/hyprutils
Source0: https://github.com/hyprwm/hyprutils/archive/v0.14.4/hyprutils-0.14.4.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc-c++
BuildRequires: pkgconfig(gtest)
BuildRequires: pkgconfig(pixman-1)
%endif

%description
Small C++ library for utilities used across the Hypr ecosystem

%package devel
Summary: Development files for hyprutils
Requires: hyprutils%{?_isa} = %{version}-%{release}

%description devel
Headers, pkg-config file and CMake files for hyprutils.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_cmake \
  -DCMAKE_SKIP_RPATH=ON
%oreon_cmake_build

%install
%oreon_cmake_install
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
