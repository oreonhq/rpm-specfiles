# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash be8248a17dedd6ccbaab2fcc45835bb0502d062e40fbded3bc56028ce5eb7acc
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           potrace
Version:        1.16
Release:        1%{?dist}
Summary:        Bitmap to vector tracer
License:        GPL-2.0-or-later
URL:            https://potrace.sourceforge.net
Source0:        https://downloads.sourceforge.net/potrace/potrace-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  zlib-devel

%description
Potrace is a tool for tracing a bitmap, which means, transforming a bitmap into
a smooth, scalable image. The input is a bitmap, and the output is one of
several vector file formats.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers and the library for developing applications that use libpotrace.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_configure \
    --disable-static \
    --with-libpotrace
%oreon_make

%install
%oreon_make_install
find %{buildroot} -name '*.la' -delete
%oreon_autosplit

%ldconfig_scriptlets

%oreon_files
%license COPYING
%doc AUTHORS NEWS README

%oreon_files devel

%changelog
%autochangelog
