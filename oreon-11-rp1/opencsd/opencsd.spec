# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash dd797682cdf31234515649d2ea3d289c3ab519af3fbcd58938f483de9a64dd9d
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: opencsd
Version: 1.9.0
Release: 1%{?dist}
Summary: An open source CoreSight(tm) Trace Decode library
License: BSD-3-Clause
URL: https://github.com/Linaro/OpenCSD
Source0: https://github.com/Linaro/OpenCSD/archive/v%{version}.tar.gz#/OpenCSD-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: make
BuildRequires: python3

%description
This library provides an API suitable for the decode of ARM(r)
CoreSight(tm) trace streams.

%package devel
Summary: Development files for the CoreSight(tm) Trace Decode library
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The opencsd-devel package contains headers and libraries needed
to develop CoreSight(tm) trace decoders.

%prep
%oreon_sha256
%autosetup -p1 -n OpenCSD-%{version}

%build
cd decoder/build/linux
export CFLAGS="%{build_cflags}"
export CXXFLAGS="%{build_cxxflags}"
export LDFLAGS="%{build_ldflags}"
LIB_PATH=%{_lib} %make_build MASTER_CC=%{__cc} MASTER_CXX=%{__cxx} MASTER_LINKER=%{__cxx}

%install
cd decoder/build/linux
PREFIX=%{buildroot}%{_prefix} LIB_PATH=%{_lib} make MASTER_CC=%{__cc} MASTER_CXX=%{__cxx} MASTER_LINKER=%{__cxx} install install_man DISABLE_STATIC=1 DEF_SO_PERM=755
%oreon_autosplit

%check
LD_LIBRARY_PATH=%{buildroot}%{_libdir} %{python3} decoder/tests/run_pkt_decode_tests.py --bin-dir %{buildroot}%{_bindir}

%oreon_files
%license LICENSE
%doc HOWTO.md README.md

%oreon_files devel
%doc decoder/docs/prog_guide/*

%changelog
%autochangelog
