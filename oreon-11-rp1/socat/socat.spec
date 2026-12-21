# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 06602ffd591e98c75b3dc1d66f0f19136cc666b0b2d95caad987d6ab2cb28097

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check

Name: socat
Version: 1.8.1.3
Release: 1%{?dist}
Summary: Multipurpose relay for bidirectional data transfer
License: GPL-2.0-or-later
URL: http://www.dest-unreach.org/socat/
Source0: http://www.dest-unreach.org/socat/download/socat-%{version}.tar.gz
Patch0: openssl4.patch

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: make
BuildRequires: openssl-devel
BuildRequires: readline-devel

%description
socat is a command line based utility that establishes two bidirectional
byte streams and transfers data between them.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure --disable-libwrap
%make_build

%install
%make_install
%oreon_autosplit

%check
%if %{with check}
make test
%endif

%oreon_files
%license COPYING
%doc CHANGES README

%changelog
%autochangelog
