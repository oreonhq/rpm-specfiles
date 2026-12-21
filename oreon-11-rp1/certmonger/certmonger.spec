# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 82c954ad39890b36bdeacf93695a9084cf2091d37034fd95117940c08fb83b0c
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           certmonger
Version:        0.80.1
Release:        1%{?dist}
Summary:        Certificate status monitor and enrollment client
License:        GPL-3.0-or-later
URL:            https://codeberg.org/freeipa/certmonger
Source0:        https://codeberg.org/freeipa/certmonger/archive/%{version}.tar.gz
Patch0:         certmonger-nss-replace-cert.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  gettext-devel
BuildRequires:  pkgconf
BuildRequires:  make
BuildRequires:  clang
BuildRequires:  systemd-devel
BuildRequires:  systemd-rpm-macros
BuildRequires:  dbus-devel
BuildRequires:  libtalloc-devel
BuildRequires:  libtevent-devel
BuildRequires:  nss-devel
BuildRequires:  nspr-devel
BuildRequires:  openssl-devel
BuildRequires:  libxml2-devel
BuildRequires:  libcurl-devel
BuildRequires:  jansson-devel
BuildRequires:  krb5-devel
BuildRequires:  openldap-devel
BuildRequires:  libidn2-devel
BuildRequires:  libuuid-devel
BuildRequires:  popt-devel
BuildRequires:  diffutils
BuildRequires:  expect
BuildRequires:  which
BuildRequires:  dos2unix
BuildRequires:  nss-tools
BuildRequires:  openssl
BuildRequires:  dbus-x11
BuildRequires:  python-dbus

Requires:       dbus
%{?systemd_requires}

%description
Certmonger monitors certificates and asks a CA to renew them.

%prep
%oreon_sha256
%autosetup -n certmonger -p1

%build
autoreconf -fi
%oreon_configure \
    --enable-systemd \
    --enable-tmpfiles \
    --with-homedir=/run/certmonger \
    --with-tmpdir=/run/certmonger \
    --enable-pie \
    --enable-now \
    --disable-dsa
%make_build

%install
%make_install
%oreon_filelist

%check
%make_build check

%post
%systemd_post certmonger.service

%preun
%systemd_preun certmonger.service

%postun
%systemd_postun_with_restart certmonger.service

%files -f %{_builddir}/%{name}.files

%changelog
%autochangelog
