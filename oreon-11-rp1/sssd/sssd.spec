# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 449d2e69dfc7fbbadaf971514561482abdcabd08014ea942323a28862de9f328

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global sssdstatedir %{_localstatedir}/lib/sss
%global dbpath %{sssdstatedir}/db
%global gpocachepath %{sssdstatedir}/gpo_cache
%global pipepath %{sssdstatedir}/pipes
%global pubconfpath %{sssdstatedir}/pubconf
%global mcpath %{sssdstatedir}/mc

Name:           sssd
Version:        2.13.2
Release:        1%{?dist}
Summary:        System Security Services Daemon
License:        GPL-3.0-or-later
URL:            https://sssd.io
Source0:        https://github.com/SSSD/sssd/releases/download/%{version}/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  libxslt
BuildRequires:  docbook-style-xsl
BuildRequires:  keyutils-libs-devel
BuildRequires:  libunistring-devel
BuildRequires:  openldap-devel
BuildRequires:  pam-devel
BuildRequires:  libsemanage-devel
BuildRequires:  check-devel
BuildRequires:  ding-libs-devel
BuildRequires:  dbus-devel
BuildRequires:  glib2-devel
BuildRequires:  krb5-devel
BuildRequires:  libldb-devel
BuildRequires:  libtalloc-devel
BuildRequires:  libtdb-devel
BuildRequires:  libtevent-devel
BuildRequires:  popt-devel
BuildRequires:  pcre2-devel
BuildRequires:  c-ares-devel
BuildRequires:  libnl3-devel
BuildRequires:  systemd-devel
BuildRequires:  systemd-rpm-macros
BuildRequires:  jansson-devel
BuildRequires:  libcurl-devel
BuildRequires:  p11-kit-devel
BuildRequires:  openssl-devel
BuildRequires:  samba-devel
BuildRequires:  samba-winbind
BuildRequires:  libsmbclient-devel
BuildRequires:  cifs-utils-devel
BuildRequires:  pkgconfig(libnfsidmap)
BuildRequires:  cyrus-sasl-devel
BuildRequires:  bind
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  libuuid-devel
BuildRequires:  libcap-devel

Requires:       sssd-common = %{version}-%{release}

%description
Provides a set of daemons to manage access to remote directories and
authentication mechanisms.

%package common
Summary:        Common files for the SSSD

%description common
Common files for the SSSD, including libraries, configuration, and systemd units.

%package kcm
Summary:        An implementation of a Kerberos KCM server
Requires:       sssd-common = %{version}-%{release}

%description kcm
An implementation of a Kerberos KCM server. Use this package if you want to
use the KCM: Kerberos credentials cache.

%package devel
Summary:        Development files for %{name}
Requires:       sssd-common = %{version}-%{release}

%description devel
Development files for %{name}.

%prep
%oreon_sha256
%autosetup -p1
sed -i -e 's:/usr/bin/python:/usr/bin/python3:' src/tools/sss_obfuscate

%build
%configure \
  --runstatedir=%{_rundir} \
  --disable-rpath \
  --disable-static \
  --enable-gss-spnego-for-zero-maxssf \
  --enable-nfsidmaplibdir=%{_libdir}/libnfsidmap \
  --enable-nsslibdir=%{_libdir} \
  --enable-pammoddir=%{_libdir}/security \
  --enable-sss-default-nss-plugin \
  --with-db-path=%{dbpath} \
  --with-gpo-cache-path=%{gpocachepath} \
  --with-initscript=systemd \
  --with-krb5-rcache-dir=%{_localstatedir}/cache/krb5rcache \
  --with-mcache-path=%{mcpath} \
  --with-pipe-path=%{pipepath} \
  --with-pubconf-path=%{pubconfpath} \
  --with-sssd-user=sssd \
  --with-syslog=journald \
  --with-id-provider-idp=no \
  --with-oidc-child=no \
  --without-passkey \
  --without-systemtap
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
mkdir -p %{buildroot}%{_sysconfdir}/krb5.conf.d
if [ -f %{buildroot}%{_datadir}/sssd-kcm/kcm_default_ccache ]; then
  cp %{buildroot}%{_datadir}/sssd-kcm/kcm_default_ccache %{buildroot}%{_sysconfdir}/krb5.conf.d/kcm_default_ccache
fi
%oreon_autosplit \
  kcm:%{_libexecdir}/sssd/sssd_kcm \
  kcm:%{_unitdir}/sssd-kcm.* \
  kcm:%{_datadir}/sssd-kcm/* \
  kcm:%{_sysconfdir}/krb5.conf.d/kcm_default_ccache \
  kcm:%{_mandir}/man8/sssd-kcm.*

%ldconfig_scriptlets common

%files
%license COPYING

%files common -f %{_builddir}/%{name}.files
%license COPYING

%oreon_files kcm

%oreon_files devel

%changelog
%autochangelog
