# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 18f471f131c1d55ccc02fa09565d870030c6ce92f737b89fe1b3849941ebb303

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libtatsu
Version:        1.1.1
Release:        1%{?dist}
Summary:        Library to communicate with Apple's Tatsu Signing Server
License:        LGPL-2.1-or-later
URL:            https://github.com/libimobiledevice/libtatsu
Source0:        %{url}/releases/download/%{version}/libtatsu-%{version}.tar.bz2

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libplist-2.0)
BuildRequires:  make

%description
libtatsu is a library to communicate with Apple's Tatsu Signing Server (TSS),
used by tools that work with iOS devices.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(libtatsu-1.0) = %{version}

%description devel
Headers and the pkg-config file for libtatsu.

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
%license COPYING
%doc README.md
%{_libdir}/libtatsu.so.0*

%files devel
%{_includedir}/libtatsu/
%{_libdir}/libtatsu.so
%{_libdir}/pkgconfig/libtatsu-1.0.pc

%changelog
%autochangelog
