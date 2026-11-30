# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 23cc0077e221c7d991bd0eb02150a0d49199bcca1ddf059edccee9ffd914939d

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libimobiledevice
Version:        1.4.0
Release:        1%{?dist}
Summary:        Library to communicate with iOS devices
License:        LGPL-2.1-or-later
URL:            https://libimobiledevice.org
Source0:        https://github.com/libimobiledevice/libimobiledevice/releases/download/%{version}/libimobiledevice-%{version}.tar.bz2

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(libplist-2.0)
BuildRequires:  pkgconfig(libimobiledevice-glue-1.0)
BuildRequires:  pkgconfig(libusbmuxd-2.0)
BuildRequires:  pkgconfig(libtatsu-1.0)
BuildRequires:  pkgconfig(libssl)
BuildRequires:  python3-devel
BuildRequires:  python3-cython
BuildRequires:  python3-setuptools
BuildRequires:  make

%description
libimobiledevice is a software library that talks the protocols to support
iOS devices. It does not depend on any proprietary libraries.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(libimobiledevice-1.0) = %{version}

%description devel
Headers and the pkg-config file for libimobiledevice.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure --disable-static
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete

%ldconfig_scriptlets

%files
%license COPYING.LESSER COPYING
%doc README.md AUTHORS NEWS
%{_bindir}/idevice*
%{_bindir}/afcclient
%{_libdir}/libimobiledevice-1.0.so.6*
%{python3_sitearch}/*
%{_mandir}/man1/idevice*.1*
%{_mandir}/man1/afcclient.1*

%files devel
%{_includedir}/libimobiledevice/
%{_libdir}/libimobiledevice-1.0.so
%{_libdir}/pkgconfig/libimobiledevice-1.0.pc

%changelog
%autochangelog
