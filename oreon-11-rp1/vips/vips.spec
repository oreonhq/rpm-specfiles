# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a2eb91459bd12bbe25c5a76e186efb410f56291bec4b8939a40f80228c153464
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global vips_version_base 8.19

Name:           vips
Version:        8.19.0
Release:        1%{?dist}
Summary:        C/C++ library for processing large images

License:        LGPL-2.1-or-later
URL:            https://www.libvips.org/
Source0:        https://github.com/libvips/libvips/releases/download/v%{version}/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  meson
BuildRequires:  pkgconfig
BuildRequires:  gettext
BuildRequires:  gi-docgen
BuildRequires:  doxygen
BuildRequires:  bc
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  pkgconfig(expat)
BuildRequires:  pkgconfig(fftw3)
BuildRequires:  pkgconfig(libhwy)
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(imagequant)
BuildRequires:  pkgconfig(OpenEXR)
BuildRequires:  pkgconfig(Imath)
BuildRequires:  pkgconfig(matio)
BuildRequires:  pkgconfig(cfitsio)
BuildRequires:  pkgconfig(pangoft2)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pkgconfig(cgif)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libjxl)
BuildRequires:  pkgconfig(libheif)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(libexif)
BuildRequires:  pkgconfig(libarchive)
BuildRequires:  pkgconfig(librsvg-2.0)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(libopenjp2)
BuildRequires:  pkgconfig(openslide)
BuildRequires:  pkgconfig(poppler-glib)
BuildRequires:  pkgconfig(MagickWand)
BuildRequires:  pkgconfig(libraw)
BuildRequires:  pkgconfig(libuhdr)
BuildRequires:  nifticlib-devel

Provides:       bundled(libnsgif)

Recommends:     %{name}-jxl
Recommends:     %{name}-heif
Recommends:     %{name}-magick
Recommends:     %{name}-openslide
Recommends:     %{name}-poppler

%description
VIPS is an image processing library. It is good for very large images
(even larger than the amount of RAM in your machine), and for working
with color.

This package should be installed if you want to use a program compiled
against VIPS.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains the header files and
libraries necessary for developing programs using VIPS.

%package tools
Summary:        Command-line tools for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description tools
The %{name}-tools package contains command-line tools for working with VIPS.

%package doc
Summary:        Documentation for %{name}
BuildArch:      noarch

%description doc
The %{name}-doc package contains extensive HTML documentation about VIPS and
its C++ API.

%package jxl
Summary:        JPEG XL support for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description jxl
The %{name}-jxl package contains the jxl module for VIPS, providing JPEG XL
support.

%package heif
Summary:        HEIF support for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description heif
The %{name}-heif package contains the heif module for VIPS, providing AVIF
support.

%package openslide
Summary:        OpenSlide support for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description openslide
The %{name}-openslide package contains the OpenSlide module for VIPS.

%package poppler
Summary:        Poppler support for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description poppler
The %{name}-poppler package contains the Poppler module for VIPS.

%package magick
Summary:        Magick support for %{name} using ImageMagick7
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description magick
The %{name}-magick package contains the Magick module for VIPS using
ImageMagick7.

%prep
%oreon_sha256
%autosetup -p1

%build
export CFLAGS="%{optflags} -ftree-vectorize"
export CXXFLAGS="%{optflags} -ftree-vectorize"
%meson \
    -Dnifti-prefix-dir=%{_prefix} \
    -Dcpp-docs=true \
    -Ddocs=true \
    -Dpdfium=disabled \
    %{nil}
%meson_build

%install
%meson_install
%find_lang vips%{vips_version_base}
%oreon_autosplit \
  tools:%{_bindir} \
  tools:%{_mandir}/man1 \
  doc:%{_datadir}/doc/vips \
  doc:%{_datadir}/doc/vips-cpp \
  jxl:%{_libdir}/vips-modules-%{vips_version_base}/vips-jxl.so \
  heif:%{_libdir}/vips-modules-%{vips_version_base}/vips-heif.so \
  openslide:%{_libdir}/vips-modules-%{vips_version_base}/vips-openslide.so \
  poppler:%{_libdir}/vips-modules-%{vips_version_base}/vips-poppler.so \
  magick:%{_libdir}/vips-modules-%{vips_version_base}/vips-magick.so

%check
%meson_test

%oreon_files
%doc ChangeLog README.md
%license LICENSE
%dir %{_libdir}/vips-modules-%{vips_version_base}

%oreon_files devel

%oreon_files tools

%oreon_files doc
%license LICENSE

%oreon_files jxl

%oreon_files heif

%oreon_files openslide

%oreon_files poppler

%oreon_files magick

%changelog
%autochangelog
