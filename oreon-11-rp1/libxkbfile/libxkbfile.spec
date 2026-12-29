# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7f71884e5faf56fb0e823f3848599cf9b5a9afce51c90982baeb64f635233ebf

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: libxkbfile
Version: 1.2.0
Release: 1%{?dist}
Summary: XKB file library
License: MIT
URL: https://www.x.org
Source0: https://www.x.org/pub/individual/lib/libxkbfile-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: meson
BuildRequires: pkgconfig
BuildRequires: xorgproto
BuildRequires: libX11-devel

%description
Library for reading and writing XKB description files.

%package devel
Summary: Development files for libxkbfile
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: libX11-devel
Provides: pkgconfig(xkbfile) = %{version}

%description devel
Headers and pkgconfig for libxkbfile.

%prep
%oreon_sha256
%autosetup -p1

%build
%meson
%meson_build

%install
%meson_install
%oreon_autosplit

%check
%meson_test

%oreon_files
%license COPYING

%oreon_files devel

%changelog
%autochangelog
