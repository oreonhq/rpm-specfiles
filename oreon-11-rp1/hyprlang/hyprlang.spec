# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d10a0778b646e04d83e8b90cc0f764fb96958c01a15c3c0678d95a40fc647ed5
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: hyprlang
Version: 0.6.8
Release: 1%{?dist}
Summary: A library to parse hypr config files
License: LGPL-3.0-only
URL: https://github.com/hyprwm/hyprlang
Source0: https://github.com/hyprwm/hyprlang/archive/v0.6.8/hyprlang-0.6.8.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc-c++
BuildRequires: pkgconfig(hyprutils) >= 0.7.1
%endif

%description
A library to parse hypr config files

%package devel
Summary: Development files for hyprlang
Requires: hyprlang%{?_isa} = %{version}-%{release}

%description devel
Headers, pkg-config file and CMake files for hyprlang.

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
%license LICENSE COPYRIGHT

%files devel -f %{_builddir}/%{name}-devel.files
