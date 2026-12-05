# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7bc6242d746378982a599b34de35f07d3decc9e09d5646f8fa3b87f459414a4a

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           perl-Syntax-Keyword-Try
Version:        0.31
Release:        1%{?dist}
Summary:        try/catch/finally syntax for Perl
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/dist/Syntax-Keyword-Try
Source0:        https://cpan.metacpan.org/authors/id/P/PE/PEVANS/Syntax-Keyword-Try-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  make
BuildRequires:  perl-devel
BuildRequires:  perl-generators
BuildRequires:  perl-interpreter
BuildRequires:  perl(Module::Build)
BuildRequires:  perl(XS::Parse::Keyword)
BuildRequires:  perl(Test2::V0)

Requires:       perl(XS::Parse::Keyword)

%description
Syntax::Keyword::Try adds try, catch, and finally to Perl.

%prep
%oreon_sha256
%autosetup -n Syntax-Keyword-Try-%{version}

%build
perl Build.PL --installdirs=vendor
./Build

%install
./Build install --destdir=%{buildroot} --create_packlist=0
%{_fixperms} %{buildroot}/*

%check
./Build test

%files
%license LICENSE
%doc Changes README
%{perl_vendorarch}/*
%{_mandir}/man3/*

%changelog
%autochangelog
