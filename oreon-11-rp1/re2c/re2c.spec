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

%check
%make_build check

%files
%license LICENSE
%doc CHANGELOG README.md
%{_bindir}/re2c
%{_bindir}/re2d
%{_bindir}/re2go
%{_bindir}/re2hs
%{_bindir}/re2java
%{_bindir}/re2js
%{_bindir}/re2ocaml
%{_bindir}/re2py
%{_bindir}/re2rust
%{_bindir}/re2swift
%{_bindir}/re2v
%{_bindir}/re2zig
%{_mandir}/man1/re2c.1*
%{_mandir}/man1/re2d.1*
%{_mandir}/man1/re2go.1*
%{_mandir}/man1/re2hs.1*
%{_mandir}/man1/re2java.1*
%{_mandir}/man1/re2js.1*
%{_mandir}/man1/re2ocaml.1*
%{_mandir}/man1/re2py.1*
%{_mandir}/man1/re2rust.1*
%{_mandir}/man1/re2swift.1*
%{_mandir}/man1/re2v.1*
%{_mandir}/man1/re2zig.1*
%{_datadir}/re2c/

%changelog
%autochangelog
