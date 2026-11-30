# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f835995a1225ab169723d5e4e7510e31231dbb3048c4da6de6f6a51794e4cb38
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: hyprcursor
Version: 0.1.14
Release: 1%{?dist}
Summary: A library and toolkit for the Hyprland cursor format
License: BSD-3-Clause
URL: https://github.com/hyprwm/hyprcursor
Source0: https://github.com/hyprwm/hyprcursor/archive/v0.1.14/hyprcursor-0.1.14.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc-c++
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(hyprlang) >= 0.4.2
BuildRequires: pkgconfig(librsvg-2.0)
BuildRequires: pkgconfig(libzip)
BuildRequires: pkgconfig(tomlplusplus)
%endif

%description
A library and toolkit for the Hyprland cursor format

%package devel
Summary: Development files for hyprcursor
Requires: hyprcursor%{?_isa} = %{version}-%{release}

%description devel
Headers, pkg-config file and CMake files for hyprcursor.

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
