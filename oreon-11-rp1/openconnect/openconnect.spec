# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a2bedce3aa4dfe75e36e407e48e8e8bc91d46def5335ac9564fbf91bd4b2413e

Name: openconnect
Version: 9.12
Release: 1%{?dist}
Summary: Open client for Cisco AnyConnect and compatible VPNs
License: LGPL-2.1-only
URL: https://www.infradead.org/openconnect/
Source0: https://www.infradead.org/openconnect/download/openconnect-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: make
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: gettext
BuildRequires: pkgconfig(gnutls)
BuildRequires: pkgconfig(krb5)
BuildRequires: pkgconfig(libproxy-1.0)
BuildRequires: pkgconfig(libtasn1)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(liblz4)
BuildRequires: pkgconfig(p11-kit-1)
BuildRequires: pkgconfig(libpcsclite)
BuildRequires: pkgconfig(tss2-esys)
BuildRequires: pkgconfig(zlib)
BuildRequires: pkgconfig(libpskc)
BuildRequires: python3
Requires: vpnc-scripts

%description
OpenConnect connects to Cisco AnyConnect, Pulse, GlobalProtect, and
compatible SSL VPN services.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%prep
%oreon_sha256
%autosetup -n openconnect-%{version} -p1

%build
%configure \
  --disable-static \
  --with-vpnc-script=%{_prefix}/lib/vpnc-script \
  --with-gnutls
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete -print
%find_lang openconnect

%check
make check

%ldconfig_scriptlets

%files -f openconnect.lang
%license COPYING.LGPL
%doc README.md
%{_bindir}/openconnect
%{_libdir}/libopenconnect.so.5*
%{_mandir}/man8/openconnect.8*
%{_datadir}/bash-completion/completions/openconnect
%{_libexecdir}/openconnect/

%files devel
%{_includedir}/openconnect.h
%{_libdir}/libopenconnect.so
%{_libdir}/pkgconfig/openconnect.pc
%{_mandir}/man3/*.3*

%changelog
%autochangelog
