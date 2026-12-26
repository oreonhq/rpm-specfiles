# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e8c29fb4ab599d8478e41e8618f50db8aede9c90af27d0d2ef28ae50d5de09c3

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: time
Version: 1.10
Release: 1%{?dist}
Summary: GNU time utility
License: GPL-3.0-or-later
URL: https://www.gnu.org/software/time/
Source0: https://ftp.gnu.org/gnu/time/time-%{version}.tar.gz
Source1: time-1.9.tar.gz.sig
Source2: gpgkey-F576AAAC1B0FF849792D8CB129A794FD2272BC86.gpg

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc
BuildRequires: autoconf
BuildRequires: automake
BuildRequires: make
BuildRequires: gnupg2
BuildRequires: texinfo
BuildRequires: help2man

%description
GNU time measures how long a command takes.

%prep
%oreon_sha256
%oreon_gpgverify --key %{SOURCE2} --sig %{SOURCE1} --data %{SOURCE0}
%autosetup -p1

%build
autoreconf -fiv
%configure
%make_build

%install
%make_install
rm -f %{buildroot}%{_infodir}/dir
help2man --no-info --name 'run a command and summarize its system resource usage' -o time.1 %{buildroot}%{_bindir}/time
mkdir -p %{buildroot}%{_mandir}/man1
install -p -m 644 time.1 %{buildroot}%{_mandir}/man1/time.1

%check
%make_build check

%files
%license COPYING
%doc AUTHORS ChangeLog NEWS README
%{_bindir}/time
%{_infodir}/time.info*
%{_mandir}/man1/time.1*

%changelog
%autochangelog
