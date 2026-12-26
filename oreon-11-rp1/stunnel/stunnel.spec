# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 986a39247ba6531a2c5c460cd2f74beb15160e8f3ce452c37ba3622444701ff2

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           stunnel
Version:        5.83
Release:        1%{?dist}
Summary:        TLS offloading and load-balancing proxy
License:        GPL-2.0-or-later WITH stunnel-exception
URL:            https://www.stunnel.org/
Source0:        https://www.stunnel.org/downloads/stunnel-%{version}.tar.gz
Source1:        stunnel-%{version}.tar.gz.asc
Source2:        gpgkey-2BC7E4E67E3CC0C1BEA72F8C2EFC7FF0D416E014.gpg

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  gnupg2
BuildRequires:  openssl-devel
BuildRequires: openssl
BuildRequires: python3-cryptography

%description
stunnel is a TLS offloading and load-balancing proxy. It can be used to add
TLS encryption to existing clients and servers without code changes.

%prep
%oreon_sha256
%oreon_gpgverify --key %{SOURCE2} --sig %{SOURCE1} --data %{SOURCE0}
%autosetup
rm tests/plugins/p10_fips.py tests/plugins/p11_fips_cipher.py

%build
%configure --enable-ipv6 --disable-fips
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
mkdir -p %{buildroot}%{_sysconfdir}/stunnel
%oreon_autosplit

%check
make check

%oreon_files
%license COPYING.md COPYRIGHT.md
%dir %{_sysconfdir}/stunnel

%changelog
%autochangelog
