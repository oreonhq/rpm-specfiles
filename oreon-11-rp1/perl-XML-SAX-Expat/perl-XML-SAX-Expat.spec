# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4c016213d0ce7db2c494e30086b59917b302db8c292dcd21f39deebd9780c83f
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           perl-XML-SAX-Expat
Version:        0.51
Release:        1%{?dist}
Summary:        SAX2 driver for Expat
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
Url:            https://metacpan.org/release/XML-SAX-Expat
Source0:        https://cpan.metacpan.org/authors/id/B/BJ/BJOERN/XML-SAX-Expat-%{version}.tar.gz
BuildArch:      noarch
BuildRequires:  oreon-rpm-macros
BuildRequires:  coreutils
BuildRequires:  make
BuildRequires:  perl-generators
BuildRequires:  perl-interpreter
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(XML::NamespaceSupport) >= 0.03
BuildRequires:  perl(XML::Parser) >= 2.27
BuildRequires:  perl(XML::SAX) >= 0.03
BuildRequires:  perl(XML::SAX::Base) >= 1.00
BuildRequires: perl(Test::More)

Requires:       perl(XML::SAX) >= 0.03
Requires:       perl(XML::SAX::Base) >= 1.00
Requires:       perl(XML::Parser) >= 2.27
Requires:       perl(XML::NamespaceSupport) >= 0.03
Provides:       perl(XML::SAX::Expat) = %{version}

%description
XML::SAX::Expat is a SAX2 driver for the Expat parser, built on top of
XML::Parser.

%prep
%oreon_sha256
%setup -q -n XML-SAX-Expat-%{version}

%build
export SKIP_SAX_INSTALL=1
perl Makefile.PL INSTALLDIRS=vendor NO_PACKLIST=1 NO_PERLLOCAL=1
%{make_build}

%install
export SKIP_SAX_INSTALL=1
%{make_install}
%{_fixperms} %{buildroot}

%check
make test

%post
perl -MXML::SAX -e "XML::SAX->add_parser(q(XML::SAX::Expat))->save_parsers()" || :

%postun
if [ "$1" -eq 0 ]; then
    perl -MXML::SAX -e "XML::SAX->remove_parser(q(XML::SAX::Expat))->save_parsers()" || :
fi

%files
%doc Changes README
%{perl_vendorlib}/XML/
%{_mandir}/man3/XML::SAX::Expat*.3*

%changelog
%autochangelog
