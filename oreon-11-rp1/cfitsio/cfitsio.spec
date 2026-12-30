# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash eaf067d2df06a8d46da0041d2e57328b259c6de67d97dc4764081b013760cd73
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           cfitsio
Version:        4.8.0
Release:        1%{?dist}
Summary:        Library for manipulating FITS data files

License:        CFITSIO
URL:            https://heasarc.gsfc.nasa.gov/fitsio/
Source0:        https://heasarc.gsfc.nasa.gov/FTP/software/fitsio/c/cfitsio-%{version}.tar.gz
Patch0:         cfitsio-noversioncheck.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-gfortran
BuildRequires:  make
BuildRequires:  zlib-devel
BuildRequires:  bzip2-devel
BuildRequires:  curl-devel

%description
CFITSIO is a library of C and FORTRAN subroutines for reading and writing
data files in FITS (Flexible Image Transport System) data format. CFITSIO
simplifies the task of writing software that deals with FITS files by
providing an easy to use set of high-level routines that insulate the
programmer from the internal complexities of the FITS file format. At the
same time, CFITSIO provides many advanced features that have made it the
most widely used FITS file programming interface in the astronomical
community.

%package devel
Summary:        Headers required when building programs against cfitsio
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig

%description devel
Headers required when building a program against the cfitsio library.

%package static
Summary:        Static cfitsio library

%description static
Static cfitsio library.

%package utils
Summary:        CFITSIO based utilities
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       fpack = %{version}-%{release}
Obsoletes:      fpack <= 4.5.0-1
Provides:       fitsverify = 4.22-5
Obsoletes:      fitsverify <= 4.22-4

%description utils
This package contains utility programs provided by CFITSIO

%prep
%oreon_sha256
%autosetup -p1

%build
%configure --enable-reentrant --with-bzip2 --includedir=%{_includedir}/%{name}
%make_build

%install
%make_install
rm -f %{buildroot}%{_bindir}/cookbook
rm -f %{buildroot}%{_bindir}/smem
rm -f %{buildroot}%{_bindir}/speed
%oreon_autosplit \
  static:%{_libdir}/libcfitsio.a \
  utils:%{_bindir}

%check
make testprog
LD_LIBRARY_PATH=. ./testprog > testprog.lis
cmp -s testprog.lis testprog.out
cmp -s testprog.fit testprog.std

%oreon_files
%doc README.md ChangeLog
%license licenses/License.txt

%oreon_files devel
%doc utilities/cookbook.*

%oreon_files static
%license licenses/License.txt

%oreon_files utils

%changelog
%autochangelog
