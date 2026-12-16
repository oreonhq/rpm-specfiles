# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5d68d69710be21e86e766753d2bd25cb2ad1c853b0bc80ebe6b49a6cc507bfc0
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global commit 6f6bb1353fc84f4cc37138baa99f586750028a01

Name:           rtmpdump
Version:        2.6
Release:        1%{?dist}
Summary:        Toolkit for RTMP streams

SourceLicense:  GPL-2.0-or-later AND LGPL-2.0-or-later
License:        GPL-2.0-or-later
URL:            https://rtmpdump.mplayerhq.hu/
Source0:        https://github.com/mirror/rtmpdump/archive/%{commit}.tar.gz#/rtmpdump-%{version}.tar.gz
Patch0:         rtmpdump-nettle4.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc
BuildRequires:  gnutls-devel
BuildRequires:  libgcrypt-devel
BuildRequires:  make
BuildRequires:  nettle-devel
BuildRequires:  zlib-devel

Requires: librtmp%{?_isa} = %{version}-%{release}

%description
rtmpdump is a toolkit for RTMP streams. All forms of RTMP are supported,
including rtmp://, rtmpt://, rtmpe://, rtmpte://, and rtmps://.

%package -n librtmp
Summary:        Support library for RTMP streams
License:        LGPL-2.0-or-later

%description -n librtmp
librtmp is a support library for RTMP streams. All forms of RTMP are supported,
including rtmp://, rtmpt://, rtmpe://, rtmpte://, and rtmps://.

%package -n librtmp-devel
Summary:        Files for librtmp development
License:        LGPL-2.0-or-later
Requires:       librtmp%{?_isa} = %{version}-%{release}

%description -n librtmp-devel
librtmp is a support library for RTMP streams. The librtmp-devel package
contains include files needed to develop applications using librtmp.

%prep
%oreon_sha256
%autosetup -p1 -n rtmpdump-%{commit}

%build
%make_build SYS=posix CRYPTO=GNUTLS SHARED=yes CC="%{__cc}" OPT="%{build_cflags}" XLDFLAGS="%{build_ldflags} %{build_cflags}"

%install
%make_install CRYPTO=GNUTLS SHARED=yes prefix=%{_prefix} mandir=%{_mandir} libdir=%{_libdir} sbindir=%{_sbindir} install
rm -v %{buildroot}%{_libdir}/librtmp.a

%files
%doc README
%license COPYING
%{_bindir}/rtmpdump
%{_sbindir}/rtmpsrv
%{_sbindir}/rtmpgw
%{_sbindir}/rtmpsuck
%{_mandir}/man1/rtmpdump.1*
%{_mandir}/man8/rtmpgw.8*

%files -n librtmp
%doc ChangeLog
%license librtmp/COPYING
%{_libdir}/librtmp.so.1

%files -n librtmp-devel
%{_includedir}/librtmp/
%{_libdir}/librtmp.so
%{_libdir}/pkgconfig/librtmp.pc
%{_mandir}/man3/librtmp.3*

%changelog
%autochangelog
