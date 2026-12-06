# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9c84a51be4cdb47bf88766ecab051fe092016472969e39f4acdba009885faabe
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: perl-XML-XPath
Version: 1.49
Release: 1%{?dist}
Summary: Parse and evaluate XPath statements
License: Artistic-2.0
URL: https://metacpan.org/release/XML-XPath
Source0: https://cpan.metacpan.org/authors/id/M/MA/MANWAR/XML-XPath-%{version}.tar.gz
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: coreutils
BuildRequires: make
BuildRequires: perl-generators
BuildRequires: perl-interpreter
BuildRequires: perl(ExtUtils::MakeMaker)
BuildRequires: perl(Test::More)
BuildRequires: perl(Path::Tiny) >= 0.076
BuildRequires: perl(XML::Parser) >= 2.23
BuildRequires: perl(Scalar::Util) >= 1.45

Provides: perl(XML::XPath) = %{version}
Provides: perl(XML::XPath::XMLParser) = %{version}

%description
XML::XPath parses an XML document and evaluates XPath expressions against it.
XML::XPath::XMLParser is the parser that module uses.

%prep
%oreon_sha256
%setup -q -n XML-XPath-%{version}

%build
perl Makefile.PL INSTALLDIRS=vendor NO_PACKLIST=1 NO_PERLLOCAL=1
%{make_build}

%install
%{make_install}
%{_fixperms} %{buildroot}

%check
make test

%files
%license LICENSE
%doc Changes README TODO
%{_bindir}/xpath
%{perl_vendorlib}/XML/XPath.pm
%{perl_vendorlib}/XML/XPath/
%{_mandir}/man3/XML::XPath*

%changelog
%autochangelog
