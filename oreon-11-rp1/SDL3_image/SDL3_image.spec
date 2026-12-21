# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e8223b424bc7541cf84ffff5cf7e4f24ec3711c60462cb1bd6dc1d7bd7f25477
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: SDL3_image
Version: 3.4.8
Release: 1%{?dist}
Summary: Image loading library for SDL3
License: Zlib AND (HPND-Pbmplus AND Zlib) AND MIT AND (MIT OR Unlicense)
URL: https://github.com/libsdl-org/SDL_image
Source0: https://github.com/libsdl-org/SDL_image/releases/download/release-3.4.8/SDL3_image-3.4.8.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gcc
BuildRequires: pkgconfig(sdl3)
BuildRequires: pkgconfig(libavif)
BuildRequires: pkgconfig(libjxl)
BuildRequires: pkgconfig(libpng)
BuildRequires: pkgconfig(libjpeg)
BuildRequires: pkgconfig(libtiff-4)
BuildRequires: pkgconfig(libwebp)
BuildRequires: pkgconfig(zlib)
%endif

%description
SDL_image is an image file loading library. It loads images as SDL surfaces and
textures, and supports the most common image formats.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: cmake-filesystem
%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package tests
Summary: Installed tests for SDL3_image
Requires: SDL3_image%{?_isa} = %{version}-%{release}

%description tests
This package contains the installed tests for SDL3_image.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_cmake -DSDLIMAGE_ANI=ON -DSDLIMAGE_ANI_SAVE=ON -DSDLIMAGE_AVIF=ON -DSDLIMAGE_AVIF_SAVE=ON -DSDLIMAGE_AVIF_SHARED=ON -DSDLIMAGE_BACKEND_STB=OFF -DSDLIMAGE_BMP=ON -DSDLIMAGE_BMP_SAVE=ON -DSDLIMAGE_DEPS_SHARED=ON -DSDLIMAGE_GIF=ON -DSDLIMAGE_GIF_SAVE=ON -DSDLIMAGE_INSTALL=ON -DSDLIMAGE_INSTALL_CPACK=ON -DSDLIMAGE_INSTALL_MAN=ON -DSDLIMAGE_JPG=ON -DSDLIMAGE_JPG_SAVE=ON -DSDLIMAGE_JXL=ON -DSDLIMAGE_LBM=ON -DSDLIMAGE_PCX=ON -DSDLIMAGE_PNG=ON -DSDLIMAGE_PNG_LIBPNG=ON -DSDLIMAGE_PNG_SAVE=ON -DSDLIMAGE_PNG_SHARED=ON -DSDLIMAGE_PNM=ON -DSDLIMAGE_QOI=ON -DSDLIMAGE_RELOCATABLE=OFF -DSDLIMAGE_SAMPLES=ON -DSDLIMAGE_SAMPLES_INSTALL=ON -DSDLIMAGE_STRICT=OFF -DSDLIMAGE_SVG=ON -DSDLIMAGE_TESTS=ON -DSDLIMAGE_TESTS_INSTALL=ON -DSDLIMAGE_TGA=ON -DSDLIMAGE_TGA_SAVE=ON -DSDLIMAGE_TIF=ON -DSDLIMAGE_TIF_SHARED=ON -DSDLIMAGE_VENDORED=OFF -DSDLIMAGE_WEBP=ON -DSDLIMAGE_WEBP_SAVE=ON -DSDLIMAGE_WEBP_SHARED=ON -DSDLIMAGE_WERROR=OFF -DSDLIMAGE_XCF=ON -DSDLIMAGE_XPM=ON -DSDLIMAGE_XV=ON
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
python3 - %{_builddir}/%{name} << 'PY'
import sys
from pathlib import Path
base = sys.argv[1]
rules = [
    ('tests', ('installed-tests',)),
]
moved = {name: [] for name, _ in rules}
for suffix in ('.files', '-devel.files'):
    lst = Path(base + suffix)
    if not lst.exists():
        continue
    keep = []
    for line in lst.read_text().splitlines():
        item = line.split()[-1] if line else ''
        for name, needles in rules:
            if any(n in item for n in needles):
                moved[name].append(line)
                break
        else:
            keep.append(line)
    lst.write_text('\n'.join(keep) + ('\n' if keep else ''))
for name, lines in moved.items():
    out = Path(base + '-' + name + '.files')
    prev = out.read_text().splitlines() if name == 'devel' and out.exists() else []
    out.write_text('\n'.join(prev + lines) + ('\n' if prev + lines else ''))
PY

%files -f %{_builddir}/%{name}.files
%license LICENSE.txt
%doc CHANGES.txt README.md

%files devel -f %{_builddir}/%{name}-devel.files

%files tests -f %{_builddir}/%{name}-tests.files
