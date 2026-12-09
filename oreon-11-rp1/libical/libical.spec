# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash cd486bb3ece8256c34f1a236e174992c66ecb46b592a65f3f55d24d49eb66a5d
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%undefine __cmake_in_source_build

Summary:	Reference implementation of the iCalendar data type and serialization format
Name:		libical
Version:	4.0.8
Release:	%{autorelease}
License:	LGPL-2.1-only OR MPL-2.0
URL:		https://libical.github.io/libical/
Source0:        https://github.com/%{name}/%{name}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires:	clang
BuildRequires:	cmake
BuildRequires:	gi-docgen
BuildRequires:	ninja-build
BuildRequires:	pkgconfig
BuildRequires:	pkgconfig(gobject-2.0)
BuildRequires:	pkgconfig(gobject-introspection-1.0)
BuildRequires:	pkgconfig(libxml-2.0)
BuildRequires:	pkgconfig(icu-i18n)
BuildRequires:	pkgconfig(icu-uc)
BuildRequires:	icu
BuildRequires:	perl(Getopt::Std)
BuildRequires:	perl(lib)
BuildRequires:	python3
BuildRequires:	python3-pip
BuildRequires:	python3-gobject
BuildRequires:	vala
Requires:	tzdata

%description
Reference implementation of the iCalendar data type and serialization format
used in dozens of calendaring and scheduling products.

%package devel
Summary:	Development files for libical
Requires:	%{name}%{?_isa} = %{version}-%{release}

%description devel
The libical-devel package contains libraries and header files for developing
applications that use libical.

%package glib
Summary:	GObject wrapper for libical library
Requires:	%{name}%{?_isa} = %{version}-%{release}

%description glib
This package provides a GObject wrapper for libical library with support
of GObject Introspection.

%package glib-doc
Summary:	Documentation files for %{name}-glib
BuildArch:	noarch

%description glib-doc
This package contains developer documentation for %{name}-glib.

%package glib-devel
Summary:	Development files for building against %{name}-glib
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}
Requires:	%{name}-glib%{?_isa} = %{version}-%{release}

%description glib-devel
Development files needed for building things which link against %{name}-glib.

%prep
%oreon_sha256
%autosetup -p1 -S gendiff

%build
%{cmake} \
  -DLIBICAL_GOBJECT_INTROSPECTION:BOOL=true \
  -DLIBICAL_GLIB:BOOL=true \
  -DLIBICAL_GLIB_VAPI:BOOL=true \
  -DLIBICAL_JAVA_BINDINGS:BOOL=false \
  -DLIBICAL_BUILD_TESTING:BOOL=true

%cmake_build -j1

%install
%cmake_install

rm -f %{buildroot}/%{_libexecdir}/libical/ical-glib-src-generator
rm -f %{buildroot}/%{_libdir}/cmake/LibIcal/IcalGlibSrcGenerator.cmake
rm -f %{buildroot}/%{_libdir}/cmake/LibIcal/IcalGlibSrcGenerator-noconfig.cmake

%oreon_autosplit \
  glib:%{_libdir}/libical-glib.so.* \
  glib:%{_libdir}/girepository-1.0/ICalGLib* \
  glib-devel:%{_libdir}/libical-glib.so \
  glib-devel:%{_libdir}/pkgconfig/libical-glib.pc \
  glib-devel:%{_includedir}/libical-glib/* \
  glib-devel:%{_datadir}/gir-1.0/ICalGLib* \
  glib-devel:%{_datadir}/vala/vapi/libical-glib* \
  glib-doc:%{_datadir}/doc/libical-glib/* \
  glib-doc:%{_datadir}/gtk-doc/html/libical-glib/*

%check
%ctest

%ldconfig_scriptlets

%oreon_files
%doc README.md
%license COPYING.LESSER.txt
%license LICENSE.txt

%oreon_files devel
%doc doc/UsingLibical.md

%ldconfig_scriptlets glib

%oreon_files glib

%oreon_files glib-devel

%oreon_files glib-doc

%changelog
%autochangelog
