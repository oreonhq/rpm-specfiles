# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 03e084b994cbeffc8c3dd13303b2cb805f44d8f2c3b79f7690d7e3fc7f6215ad

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libepubgen
Version:        0.1.1
Release:        1%{?dist}
Summary:        EPUB generator for librevenge
License:        MPL-2.0
URL:            https://sourceforge.net/projects/libepubgen
Source0:        https://downloads.sourceforge.net/libepubgen/libepubgen-%{version}/libepubgen-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  boost-devel
BuildRequires:  pkgconfig(librevenge-0.0)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  make
BuildRequires: pkgconfig(cppunit)

%description
A library that generates EPUB documents from librevenge document interfaces.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig(librevenge-0.0)
Provides:       pkgconfig(libepubgen-0.1) = %{version}

%description devel
Headers and the pkg-config file for libepubgen.

%prep
%oreon_sha256
%autosetup -p1

%build
autoreconf -fi
%configure --disable-static
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete

%check
%make_build check

%ldconfig_scriptlets

%files
%license COPYING
%doc README NEWS
%{_libdir}/libepubgen-0.1.so.1*

%files devel
%{_includedir}/libepubgen-0.1/
%{_libdir}/libepubgen-0.1.so
%{_libdir}/pkgconfig/libepubgen-0.1.pc

%changelog
%autochangelog
