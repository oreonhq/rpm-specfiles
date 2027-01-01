# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 84b1493efe967e85070c69e78b04dc55edc5c5718f9d6b77929762cb2abed278

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check

Name:           ragel
Version:        7.0.4
Release:        1%{?dist}
Summary:        Finite state machine compiler
License:        GPL-2.0-or-later
URL:            https://www.colm.net/open-source/ragel/index.html
Source0:        https://www.colm.net/files/ragel/ragel-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  automake
BuildRequires:  autoconf
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  colm
BuildRequires:  transfig
BuildRequires:  colm-devel

%description
Ragel compiles executable finite state machines from regular languages.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure --disable-static --with-colm=%{_prefix}
%make_build

%install
%make_install
rm -f %{buildroot}%{_libdir}/*.la %{buildroot}%{_libdir}/*.a
install -D -p -m 644 ragel.vim %{buildroot}%{_datadir}/vim/vimfiles/syntax/ragel.vim
%oreon_autosplit nodevel

%check
src/ragel -v

%oreon_files
%license COPYING
%doc README

%changelog
%autochangelog
