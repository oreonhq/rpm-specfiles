# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4924c6f530105bcd5b9e9e33c48a2ae1bfd889222c8480bc41601110efc864d0

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           chrony
Version:        4.9
Release:        1%{?dist}
Summary:        NTP client and server
License:        GPL-2.0-only
URL:            https://chrony-project.org
Source0:        https://chrony-project.org/releases/%{name}-%{version}.tar.gz
Source1:        chrony.sysusers
Source2:        chrony.tmpfiles

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  gnutls-devel
BuildRequires:  libcap-devel
BuildRequires:  libedit-devel
BuildRequires:  libseccomp-devel
BuildRequires:  nettle-devel
BuildRequires:  systemd-rpm-macros

%{?systemd_requires}

%description
chrony is a versatile implementation of the Network Time Protocol (NTP).
It can synchronise the system clock with NTP servers, reference clocks,
and manual input, and can also operate as an NTP server.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure \
  --with-user=_chrony \
  --with-sendmail=%{_sbindir}/sendmail \
  --enable-ntp-signd \
  --enable-scfilter
%make_build

%install
%make_install
install -D -p -m 644 examples/chrony.conf.example1 %{buildroot}%{_sysconfdir}/chrony.conf
install -D -p -m 644 examples/chronyd.service %{buildroot}%{_unitdir}/chronyd.service
install -D -p -m 644 examples/chrony-wait.service %{buildroot}%{_unitdir}/chrony-wait.service
install -D -p -m 644 %{SOURCE1} %{buildroot}%{_sysusersdir}/chrony.conf
install -D -p -m 644 %{SOURCE2} %{buildroot}%{_tmpfilesdir}/chrony.conf
mkdir -p %{buildroot}%{_prefix}/lib/systemd/ntp-units.d
echo 'chronyd.service' > %{buildroot}%{_prefix}/lib/systemd/ntp-units.d/50-chronyd.list
%oreon_autosplit skip:%{_sysconfdir}/chrony.conf

%post
%systemd_post chronyd.service

%preun
%systemd_preun chronyd.service

%postun
%systemd_postun_with_restart chronyd.service

%oreon_files
%license COPYING
%doc NEWS README
%config(noreplace) %{_sysconfdir}/chrony.conf

%changelog
%autochangelog
