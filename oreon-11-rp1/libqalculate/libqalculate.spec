# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 85a17abe83461f1b9a1eba15b4bf610363c772bf886aa9cb743e9b6d1002c46d

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libqalculate
Version:        5.12.0
Release:        1%{?dist}
Summary:        Multi-purpose desktop calculator library
License:        GPL-2.0-or-later
URL:            https://qalculate.github.io
Source0:        https://github.com/Qalculate/libqalculate/archive/refs/tags/v%{version}.tar.gz#/libqalculate-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  automake
BuildRequires:  autoconf
BuildRequires:  libtool
BuildRequires:  gettext-devel
BuildRequires:  intltool
BuildRequires:  pkgconf
BuildRequires:  curl-devel
BuildRequires:  gmp-devel
BuildRequires:  libicu-devel
BuildRequires:  libxml2-devel
BuildRequires:  mpfr-devel
BuildRequires:  readline-devel
BuildRequires:  make

%description
A multi-purpose desktop calculator library and the qalc command-line program.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       gmp-devel
Requires:       mpfr-devel
Provides:       pkgconfig(libqalculate) = %{version}

%description devel
Headers and pkgconfig files for libqalculate.

%prep
%oreon_sha256
%autosetup -p1
NOCONFIGURE=1 ./autogen.sh

%build
%configure
%make_build

%install
%make_install
%find_lang %{name} --all-name

%check
%make_build check

%ldconfig_scriptlets

%files -f %{name}.lang
%license COPYING
%doc README.md
%{_bindir}/qalc
%{_libdir}/libqalculate.so.*
%{_datadir}/qalculate/
%{_mandir}/man1/qalc.1*

%files devel
%{_includedir}/libqalculate/
%{_libdir}/libqalculate.so
%{_libdir}/pkgconfig/libqalculate.pc


%changelog
%autochangelog

