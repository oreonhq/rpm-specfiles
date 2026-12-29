# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 75bf2696445e831d0d44e0d9f2909eeffc18c09757f222b2fb025f7e59fe130b

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: re2c
Version: 4.6
Release: 1%{?dist}
Summary: Lexer generator for C, C++ and Go
License: LicenseRef-Oreon-Public-Domain
URL: https://re2c.org/
Source0: https://github.com/skvadrik/re2c/releases/download/%{version}/re2c-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: make
BuildRequires: python3

%description
re2c is a free and open-source lexer generator for C, C++ and Go.

%prep
%oreon_sha256
%autosetup

%build
%configure
%make_build

%install
%make_install
%oreon_autosplit nodevel

%check
%make_build check

%oreon_files
%license LICENSE
%doc CHANGELOG README.md

%changelog
%autochangelog
