# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 47653e376554adbb617d2f1da15394b6a163264e2410c2bff3581347a14890e3

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check

Name:           ragel
Version:        6.11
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

%description
Ragel compiles executable finite state machines from regular languages.

%prep
%oreon_sha256
%autosetup -p1

%build
export CXXFLAGS="%{optflags} -std=gnu++98"
%configure
%make_build

%install
%make_install
install -D -p -m 644 ragel.vim %{buildroot}%{_datadir}/vim/vimfiles/syntax/ragel.vim

%check
ragel/ragel -v

%files
%license COPYING
%doc README ChangeLog CREDITS
%{_bindir}/ragel
%{_mandir}/man1/ragel.1*
%{_datadir}/vim/vimfiles/syntax/ragel.vim

%changelog
%autochangelog
