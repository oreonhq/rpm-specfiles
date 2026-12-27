# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9a5d920d9bfbfda561a9e14fad286f3d76906d037c5a152c75c895539da5df04

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           unbound
Version:        1.26.3
Release:        1%{?dist}
Summary:        Validating, recursive, and caching DNS(SEC) resolver
License:        BSD-3-Clause
URL:            https://nlnetlabs.nl/projects/unbound/
Source0:        https://nlnetlabs.nl/downloads/unbound/unbound-%{version}.tar.gz
Source1:        unbound.service
Source2:        unbound.sysusers
Source3:        tmpfiles-unbound.conf
Source4:        unbound-anchor.service
Source5:        unbound-anchor.timer
Source6:        root.anchor

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  openssl-devel
BuildRequires:  libevent-devel
BuildRequires:  expat-devel
BuildRequires:  libnghttp2-devel
BuildRequires:  hiredis-devel
BuildRequires:  systemd-devel
BuildRequires:  systemd-rpm-macros

Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Recommends:     %{name}-anchor%{?_isa} = %{version}-%{release}

%description
Unbound is a validating, recursive, and caching DNS(SEC) resolver.

%package libs
Summary:        libunbound, the validating stub resolver library

%description libs
The libunbound shared library and the DNSSEC root trust anchor it uses.

%package devel
Summary:        Development files for libunbound
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Requires:       openssl-devel
Provides:       pkgconfig(libunbound) = %{version}

%description devel
Headers and the pkg-config file for libunbound.

%package anchor
Summary:        DNSSEC trust anchor maintenance tool
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description anchor
unbound-anchor keeps the root trust anchor current using RFC 5011 rollover.

%package utils
Summary:        Unbound DNS lookup utilities
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description utils
unbound-host, a DNS lookup tool that can validate DNSSEC.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure \
  --disable-rpath \
  --disable-static \
  --enable-pie \
  --enable-relro-now \
  --enable-subnet \
  --enable-cachedb \
  --enable-systemd \
  --disable-gost \
  --with-pthreads \
  --with-libevent \
  --with-ssl \
  --with-libnghttp2 \
  --with-libhiredis \
  --with-username=unbound \
  --with-chroot-dir="" \
  --with-conf-file=%{_sysconfdir}/%{name}/unbound.conf \
  --with-pidfile=%{_rundir}/%{name}/%{name}.pid \
  --with-rootkey-file=%{_sharedstatedir}/%{name}/root.key
%make_build

%install
%make_install unbound-event-install
rm -f %{buildroot}%{_libdir}/*.la
install -p -D -m 0644 contrib/libunbound.pc %{buildroot}%{_libdir}/pkgconfig/libunbound.pc
install -p -D -m 0644 %{SOURCE1} %{buildroot}%{_unitdir}/unbound.service
install -p -D -m 0644 %{SOURCE4} %{buildroot}%{_unitdir}/unbound-anchor.service
install -p -D -m 0644 %{SOURCE5} %{buildroot}%{_unitdir}/unbound-anchor.timer
install -p -D -m 0644 %{SOURCE2} %{buildroot}%{_sysusersdir}/%{name}.conf
install -p -D -m 0644 %{SOURCE3} %{buildroot}%{_tmpfilesdir}/%{name}.conf
install -p -D -m 0644 %{SOURCE6} %{buildroot}%{_sharedstatedir}/%{name}/root.key
mkdir -p %{buildroot}%{_rundir}/%{name}
%oreon_autosplit \
  config:%{_sysconfdir}/%{name}/unbound.conf \
  config-replace:%{_sharedstatedir}/%{name}/root.key \
  "verify(not link owner group size mtime mode md5):%{_sharedstatedir}/%{name}/root.key" \
  "attr(0644,unbound,unbound):%{_sharedstatedir}/%{name}/root.key" \
  opt:libs:%{_libdir}/libunbound.so.8* \
  opt:libs:%{_sysusersdir}/%{name}.conf \
  opt:libs:%{_sharedstatedir}/%{name}/root.key \
  opt:anchor:%{_sbindir}/unbound-anchor \
  opt:anchor:%{_unitdir}/unbound-anchor.service \
  opt:anchor:%{_unitdir}/unbound-anchor.timer \
  opt:anchor:%{_mandir}/man8/unbound-anchor.8* \
  opt:utils:%{_sbindir}/unbound-host \
  opt:utils:%{_mandir}/man1/unbound-host.1* \
  opt:devel:%{_mandir}/man3/libunbound.3* \
  opt:devel:%{_mandir}/man3/ub_*.3*

%check
make check

%post
%systemd_post unbound.service

%preun
%systemd_preun unbound.service

%postun
%systemd_postun_with_restart unbound.service

%post anchor
%systemd_post unbound-anchor.service unbound-anchor.timer

%preun anchor
%systemd_preun unbound-anchor.service unbound-anchor.timer

%postun anchor
%systemd_postun unbound-anchor.service unbound-anchor.timer

%oreon_files
%doc doc/CREDITS doc/FEATURES
%dir %{_sysconfdir}/%{name}
%attr(0775,unbound,root) %dir %{_rundir}/%{name}

%oreon_files libs
%license LICENSE
%dir %attr(0755,unbound,unbound) %{_sharedstatedir}/%{name}

%oreon_files devel

%oreon_files anchor

%oreon_files utils

%changelog
%autochangelog
