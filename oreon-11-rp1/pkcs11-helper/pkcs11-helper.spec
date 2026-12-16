# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4c5815ba910cabf26df08d449ca2909daf4538c9899aa7f7fadc61229d3488a9

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           pkcs11-helper
Version:        1.30.0
Release:        1%{?dist}
Summary:        Helper library for multiple PKCS#11 providers
License:        GPL-2.0-only OR BSD-3-Clause
URL:            https://github.com/OpenSC/pkcs11-helper
Source0:        %{url}/releases/download/%{name}-%{version}/%{name}-%{version}.tar.bz2
Patch0:         pkcs11-helper-openssl4.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(gnutls)
BuildRequires:  pkgconfig(nss)
BuildRequires:  make

%description
pkcs11-helper is a library that simplifies the interaction with PKCS#11
providers for applications that need to access cryptographic tokens.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(libpkcs11-helper-1) = %{version}

%description devel
Headers and the pkg-config file for pkcs11-helper.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure --disable-static --enable-slotevent --enable-threading
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete

%ldconfig_scriptlets

%files
%license COPYING COPYING.BSD COPYING.GPL
%doc README AUTHORS
%{_libdir}/libpkcs11-helper.so.1*

%files devel
%{_includedir}/pkcs11-helper-1.0/
%{_libdir}/libpkcs11-helper.so
%{_libdir}/pkgconfig/libpkcs11-helper-1.pc
%{_mandir}/man8/pkcs11-helper-1.8*

%changelog
%autochangelog
