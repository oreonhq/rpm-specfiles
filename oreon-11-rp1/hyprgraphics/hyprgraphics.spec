# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash fea19225b0bf46912e8a78f3ab35aa1680f5517c6c207b997ac4b4f088de1a02
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: hyprgraphics
Version: 0.7.0
Release: 1%{?dist}
Summary: Small C++ library for graphics / resource utilities used across the Hypr ecosystem
License: BSD-3-Clause
URL: https://github.com/hyprwm/hyprgraphics
Source0: https://github.com/hyprwm/hyprgraphics/archive/v0.7.0/hyprgraphics-0.7.0.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc-c++
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(egl)
BuildRequires: pkgconfig(glesv2)
BuildRequires: pkgconfig(hyprutils)
BuildRequires: pkgconfig(libdrm)
BuildRequires: pkgconfig(libheif)
BuildRequires: pkgconfig(libjxl)
BuildRequires: pkgconfig(libjxl_cms)
BuildRequires: pkgconfig(libjxl_threads)
BuildRequires: pkgconfig(libjpeg)
BuildRequires: pkgconfig(libmagic)
BuildRequires: pkgconfig(libpng)
BuildRequires: pkgconfig(librsvg-2.0)
BuildRequires: pkgconfig(libwebp)
BuildRequires: pkgconfig(pangocairo)
BuildRequires: pkgconfig(pixman-1)
%endif

%description
Small C++ library for graphics / resource utilities used across the Hypr ecosystem

%package devel
Summary: Development files for hyprgraphics
Requires: hyprgraphics%{?_isa} = %{version}-%{release}

%description devel
Headers, pkg-config file and CMake files for hyprgraphics.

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
