# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 63547d58d0185c833213885b635a2c0548201cc8f301e6587c0be1a67e1e045d
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: SDL3_ttf
Version: 3.2.2
Release: 1%{?dist}
Summary: TrueType font rendering library for SDL3
License: Zlib AND MIT
URL: https://github.com/libsdl-org/SDL_ttf
Source0: https://github.com/libsdl-org/SDL_ttf/releases/download/release-3.2.2/SDL3_ttf-3.2.2.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc
BuildRequires: pkgconfig(sdl3)
BuildRequires: pkgconfig(freetype2)
BuildRequires: pkgconfig(harfbuzz)
BuildRequires: pkgconfig(plutosvg)
%endif

%description
This library is a wrapper around FreeType, allowing you to use TrueType fonts
to render text in SDL applications.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: SDL3-devel%{?_isa}
%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_cmake -DSDLTTF_HARFBUZZ=ON -DSDLTTF_INSTALL=ON -DSDLTTF_INSTALL_CPACK=ON -DSDLTTF_INSTALL_MAN=ON -DSDLTTF_PLUTOSVG=ON -DSDLTTF_RELOCATABLE=OFF -DSDLTTF_SAMPLES=ON -DSDLTTF_SAMPLES_INSTALL=ON -DSDLTTF_STRICT=ON -DSDLTTF_VENDORED=OFF -DSDLTTF_WERROR=OFF
%oreon_cmake_build

%install
%oreon_cmake_install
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
%license LICENSE.txt
%doc README.md CHANGES.txt

%files devel -f %{_builddir}/%{name}-devel.files
