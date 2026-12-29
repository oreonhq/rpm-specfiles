# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e2ec49090744383cdbe7df808c1cedaafba06a97be8dc4211fe546ba585f12cb

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: harfbuzz
Version: 15.2.0
Release: 3%{?dist}
Summary: Text shaping library
License: MIT
URL: https://github.com/harfbuzz/harfbuzz
Source0: https://github.com/harfbuzz/harfbuzz/releases/download/%{version}/harfbuzz-%{version}.tar.xz

BuildRequires: oreon-rpm-macros >= 1-14
BuildRequires: gcc
BuildRequires: gcc-c++
%if %{without bootstrap}
BuildRequires: gtk-doc
BuildRequires: help2man
%endif
BuildRequires: meson
BuildRequires: python3
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(freetype2)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gobject-2.0)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(icu-uc)
BuildRequires: pkgconfig(libpng)
BuildRequires: pkgconfig(zlib)
BuildRequires: pkgconfig(glew)
BuildRequires: pkgconfig(glfw3)
BuildRequires: pkgconfig(gl)
%if %{without bootstrap}
BuildRequires: pkgconfig(chafa)
%endif

%description
HarfBuzz is a text shaping library that converts Unicode text into
positioned glyphs for display.

%package devel
Summary: Development files for HarfBuzz
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: %{name}-icu%{?_isa} = %{version}-%{release}
Requires: pkgconfig

%description devel
Headers and development files for applications using HarfBuzz.

%package icu
Summary: HarfBuzz ICU support library
Requires: %{name}%{?_isa} = %{version}-%{release}

%description icu
This package contains the HarfBuzz ICU support library.

%package tools
Summary: Utilities for inspecting and shaping fonts
Requires: %{name}%{?_isa} = %{version}-%{release}

%description tools
Command-line tools for shaping, subsetting and inspecting fonts.

%prep
%oreon_sha256
%autosetup

%build
export CXXFLAGS="${CXXFLAGS} -fno-exceptions"
%meson \
  -Dglib=enabled \
  -Dgobject=enabled \
  -Dcairo=enabled \
  -Dfreetype=enabled \
  -Dicu=enabled \
  -Dpng=enabled \
  -Dzlib=enabled \
  -Dgpu_demo=enabled \
  -Dtests=enabled \
  -Dintrospection=enabled \
%if %{without bootstrap}
  -Dchafa=enabled \
  -Ddocs=enabled
%else
  -Dchafa=disabled \
  -Ddocs=disabled
%endif
%meson_build

%install
%meson_install
%oreon_autosplit \
  opt:devel:%{_datadir}/gtk-doc \
  icu:%{_libdir}/libharfbuzz-icu.so.* \
  tools:%{_bindir}/hb-* \
  opt:tools:%{_mandir}/man1/hb-*

%check
%meson_test

%ldconfig_scriptlets

%ldconfig_scriptlets icu

%oreon_files
%license COPYING
%doc AUTHORS NEWS README.md

%oreon_files devel

%oreon_files icu

%oreon_files tools


%changelog
%autochangelog
