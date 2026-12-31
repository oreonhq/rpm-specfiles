# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash df82f6b264f98d11eeb80d85bbb10c7935fcd69c7abae1d610ce49b9a0437faf
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           openslide
Version:        4.0.1
Release:        1%{?dist}
Summary:        C library for reading virtual slides

License:        LGPL-2.1-only
URL:            https://openslide.org/
Source0:        https://github.com/%{name}/%{name}/releases/download/v%{version}/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  meson
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(libopenjp2)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(libdicom) >= 1.3.0

%description
The OpenSlide library allows programs to access virtual slide files
regardless of the underlying image format.

%package devel
Summary:        Development files for %{name}
License:        LGPL-2.1-only AND MIT
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       bundled(js-jquery) = 3.6.0

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package tools
Summary:        Command line tools for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description tools
The %{name}-tools package contains command line tools for working
with virtual slides.

%prep
%oreon_sha256
%autosetup -p1

%build
%meson -Ddoc=disabled -Dtest=disabled
%meson_build

%install
%meson_install
%oreon_autosplit \
  tools:%{_bindir} \
  tools:%{_mandir}/man1

%check
%meson_test

%oreon_files
%doc README.md CHANGELOG.md
%license COPYING.LESSER

%oreon_files devel

%oreon_files tools

%changelog
%autochangelog
