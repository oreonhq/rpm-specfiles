# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 58d9941ffaa269c399f00d0d308184c96087f7acf69aa8e3c6645e852f993ba2

Name: tslib
Version: 1.24
Release: 1%{?dist}
Summary: Touchscreen access library
License: LGPL-2.1-or-later
URL: https://github.com/libts/tslib
Source0: %{url}/releases/download/%{version}/tslib-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: make
BuildRequires: kernel-headers

%description
tslib is an abstraction layer for touchscreen panel events, as well as
a filter stack for the manipulation of those events.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
%{summary}.

%package progs
Summary: Touchscreen calibration and test programs
Requires: %{name}%{?_isa} = %{version}-%{release}

%description progs
%{summary}.

%prep
%oreon_sha256
%autosetup -n tslib-%{version}

%build
%configure --disable-static
%make_build

%install
%make_install
rm -f %{buildroot}%{_libdir}/*.la
rm -f %{buildroot}%{_libdir}/ts/*.la

%ldconfig_scriptlets

%files
%license COPYING
%doc README.md
%config(noreplace) %{_sysconfdir}/ts.conf
%{_libdir}/libts.so.0
%{_libdir}/libts.so.0.10.5
%dir %{_libdir}/ts
%{_libdir}/ts/*.so
%{_mandir}/man5/ts.conf.5*

%files devel
%{_includedir}/tslib.h
%{_libdir}/libts.so
%{_libdir}/pkgconfig/tslib.pc
%{_mandir}/man3/*

%files progs
%{_bindir}/ts_*
%{_mandir}/man1/ts_*.1*

%changelog
%autochangelog
