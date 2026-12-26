%global source0_hash 718e41717fb82a9ab3f0809d211fddcdbdef91dc198887d82b88723aa54afcd5
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           perl-Digest-Perl-MD5
Version:        1.91
Release:        1%{?dist}
Summary:        Perl implementation of the MD5 algorithm
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Digest-Perl-MD5
Source0:        https://cpan.metacpan.org/authors/id/D/DE/DELTA/Digest-Perl-MD5-%{version}.tar.gz
BuildArch:      noarch
BuildRequires:  oreon-rpm-macros
BuildRequires:  coreutils
BuildRequires:  make
BuildRequires:  perl-generators
BuildRequires:  perl-interpreter
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(integer)
BuildRequires:  perl(strict)
BuildRequires:  perl(vars)
BuildRequires:  perl(Test)

%description
Digest::Perl::MD5 is a pure Perl implementation of Ron Rivest's MD5
algorithm with the same interface as Digest::MD5.

%prep
%oreon_sha256
%autosetup -n Digest-Perl-MD5-%{version}

%build
perl Makefile.PL INSTALLDIRS=vendor NO_PACKLIST=1 NO_PERLLOCAL=1
%make_build

%install
%make_install
%{_fixperms} %{buildroot}/*
%oreon_autosplit

%check
make test

%oreon_files
%doc CHANGES

%changelog
%autochangelog
