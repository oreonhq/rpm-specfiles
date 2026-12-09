# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2ce73373892b9b70170678530dac192ec3dfe9148bb06fec7becba536fc040df
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           perl-Data-Dump
Version:        1.28
Release:        1%{?dist}
Summary:        Pretty printing of data structures
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Data-Dump
Source0:        https://cpan.metacpan.org/authors/id/G/GA/GARU/Data-Dump-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl-generators
BuildRequires:  perl-interpreter
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(Exporter)
BuildRequires:  perl(MIME::Base64)
BuildRequires:  perl(Symbol)
BuildRequires:  perl(Test)
BuildRequires:  perl(Test::More)
BuildRequires:  perl(subs)
BuildRequires:  perl(overload)
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

Requires:       perl(Exporter)
Requires:       perl(Symbol)

Provides:       perl(Data::Dump) = %{version}
Provides:       perl(Data::Dump::Trace) = %{version}
Provides:       perl(Data::Dump::Filtered) = %{version}
Provides:       perl(Data::Dump::FilterContext) = %{version}

%description
Data::Dump pretty-prints Perl data structures.

%prep
%oreon_sha256
%setup -q -n Data-Dump-%{version}

%build
perl Makefile.PL INSTALLDIRS=vendor NO_PACKLIST=1 NO_PERLLOCAL=1
%{make_build}

%install
%{make_install}
find %{buildroot} -type f -name .packlist -delete
%{_fixperms} -c %{buildroot}

%check
make test

%files
%doc README.md Changes
%{perl_vendorlib}/Data/
%{_mandir}/man3/Data::Dump*

%changelog
%autochangelog
