# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5546f1aba1c3d1812c2b47d976312d00547d1044b84b6a461323c621f396efce

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libusbmuxd
Version:        2.1.1
Release:        1%{?dist}
Summary:        Client library to multiplex connections to iOS devices
License:        LGPL-2.1-or-later
URL:            https://libimobiledevice.org
Source0:        https://github.com/libimobiledevice/libusbmuxd/releases/download/%{version}/libusbmuxd-%{version}.tar.bz2

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(libplist-2.0)
BuildRequires:  pkgconfig(libimobiledevice-glue-1.0)
BuildRequires:  make

%description
libusbmuxd is a client library for applications to handle usbmux protocol
connections when talking to iOS devices.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(libusbmuxd-2.0) = %{version}

%description devel
Headers and the pkg-config file for libusbmuxd.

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
%doc README.md AUTHORS NEWS
%{_bindir}/iproxy
%{_bindir}/inetcat
%{_libdir}/libusbmuxd-2.0.so.7*
%{_mandir}/man1/iproxy.1*
%{_mandir}/man1/inetcat.1*

%files devel
%{_includedir}/usbmuxd.h
%{_libdir}/libusbmuxd-2.0.so
%{_libdir}/pkgconfig/libusbmuxd-2.0.pc

%changelog
%autochangelog
