# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9dcfdf4ca357caa6557c04bf6e215c1ef4784d5711ab246c5400b49863a3f61b

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           perl-XS-Parse-Keyword
Version:        0.51
Release:        1%{?dist}
Summary:        XS functions for writing pluggable Perl keywords
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/dist/XS-Parse-Keyword
Source0:        https://cpan.metacpan.org/authors/id/P/PE/PEVANS/XS-Parse-Keyword-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  make
BuildRequires:  perl-devel
BuildRequires:  perl-generators
BuildRequires:  perl-interpreter
BuildRequires:  perl(Module::Build)
BuildRequires:  perl(ExtUtils::CChecker)
BuildRequires:  perl(ExtUtils::CBuilder)
BuildRequires:  perl(ExtUtils::ParseXS)
BuildRequires:  perl(File::ShareDir)
BuildRequires:  perl(Test2::V0)

Requires:       perl(File::ShareDir)

%description
XS::Parse::Keyword and XS::Parse::Infix are the C helpers other XS modules
use when they add new Perl syntax.

%prep
%oreon_sha256
%autosetup -n XS-Parse-Keyword-%{version}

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
