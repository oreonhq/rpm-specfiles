# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9af74cd9f2dde82f36eb9bab12b6c56e408f2f635f56e0b117cb29ba6dd1b31e
%global source1_hash 6fde71923f0980035b59d0d849dd1eb42122763b485739be2be1c8e8f67c448b
%global source2_hash 7de6b07984e4de92c741a6ba985861763f66ba99097281a55a7b34d9e3d93f50
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check

Summary: The GNU Scientific Library for numerical analysis
Name: gsl
Version: 2.9
Release: 1%{?dist}
URL: https://www.gnu.org/software/gsl/
VCS: git://git.savannah.gnu.org/gsl.git
License: GPL-3.0-or-later
Source0: https://ftp.gnu.org/gnu/gsl/%{name}-%{version}.tar.gz
Source1: https://ftp.gnu.org/gnu/gsl/%{name}-%{version}.tar.gz.sig
Source2: https://www.gnu.org/software/gsl/key/gsl_key.txt
Patch0: gsl-1.10-lib64.patch
Patch1: gsl-tol.patch
Patch2: gsl-test.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc
BuildRequires: gnupg2
BuildRequires: pkgconfig
BuildRequires: make

%description
The GNU Scientific Library (GSL) is a collection of routines for
numerical analysis, written in C.

%package devel
Summary: Libraries and the header files for GSL development
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The gsl-devel package contains the header files necessary for 
developing programs using the GSL (GNU Scientific Library).

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
echo '%{source2_hash}  %{SOURCE2}' | sha256sum -c -
%setup -q
%{gpgverify} --data=%{SOURCE0} --signature=%{SOURCE1} --keyring=%{SOURCE2}
%patch -P0 -p1 -b .lib64
%patch -P1 -p1 -b .tol
%patch -P2 -p1 -b .test

%build
%ifarch aarch64 ppc64 ppc64le s390 s390x x86_64 riscv64
export CFLAGS="%{optflags} -ffp-contract=off"
%endif
%configure --disable-silent-rules --disable-static
%make_build

%check
%if %{with check}
make check || ( cat */test-suite.log && exit 1 )
%endif

%install
%make_install
rm -rf %{buildroot}%{_infodir}/dir
rm -f %{buildroot}%{_libdir}/*.la
%oreon_autosplit \
  opt:devel:%{_bindir}/gsl-config \
  opt:devel:%{_mandir}/man1/gsl-config.1* \
  opt:devel:%{_mandir}/man3/gsl.3* \
  opt:devel:%{_infodir}/gsl-ref.info*

%oreon_files
%license COPYING
%doc AUTHORS ChangeLog NEWS README THANKS TODO

%oreon_files devel

%changelog
%autochangelog
