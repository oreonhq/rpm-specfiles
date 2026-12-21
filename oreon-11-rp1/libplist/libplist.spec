# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7ac42301e896b1ebe3c654634780c82baa7cb70df8554e683ff89f7c2643eb8b

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libplist
Version:        2.7.0
Release:        1%{?dist}
Summary:        Library for handling Apple binary and XML property lists
License:        LGPL-2.1-or-later
URL:            https://libimobiledevice.org
Source0:        https://github.com/libimobiledevice/libplist/releases/download/%{version}/libplist-%{version}.tar.bz2

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  python3-devel
BuildRequires:  python3-cython
BuildRequires:  python3-setuptools
BuildRequires:  make

%description
libplist is a library to handle Apple Property List format in binary or XML.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(libplist-2.0) = %{version}
Provides:       pkgconfig(libplist++-2.0) = %{version}

%description devel
Headers and pkg-config files for libplist.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure --disable-static
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete

%check
%make_build check

%ldconfig_scriptlets

%files
%license COPYING.LESSER COPYING
%doc README.md AUTHORS NEWS
%{_bindir}/plistutil
%{_libdir}/libplist-2.0.so.4*
%{_libdir}/libplist++-2.0.so.4*
%{python3_sitearch}/*
%{_mandir}/man1/plistutil.1*

%files devel
%{_includedir}/plist/
%{_libdir}/libplist-2.0.so
%{_libdir}/libplist++-2.0.so
%{_libdir}/pkgconfig/libplist-2.0.pc
%{_libdir}/pkgconfig/libplist++-2.0.pc

%changelog
%autochangelog
