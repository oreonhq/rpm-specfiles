%global source0_hash ca61027a5c7f9ce2e31285c67a0bdc4f052c62051adfb7406d79ea0f23e5c1f0
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           perl-Params-SomeUtil
Version:        1.12
Release:        1%{?dist}
Summary:        Simple, compact and correct param-checking functions
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Params-SomeUtil
Source0:        https://cpan.metacpan.org/authors/id/P/PL/PLICEASE/Params-SomeUtil-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl-devel
BuildRequires:  perl-generators
BuildRequires:  perl-interpreter
BuildRequires:  perl(:VERSION) >= 5.6
BuildRequires:  perl(Config)
BuildRequires:  perl(DynaLoader)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(ExtUtils::CBuilder) >= 0.27
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(File::Spec) >= 0.80
BuildRequires:  perl(File::Spec::Functions)
BuildRequires:  perl(File::Temp)
BuildRequires:  perl(Scalar::Util) >= 1.18
BuildRequires:  perl(Test::More) >= 0.88
BuildRequires:  perl(overload)
BuildRequires:  perl(strict)
BuildRequires:  perl(vars)
BuildRequires:  perl(warnings)

%global __provides_exclude ^(perl\\(Params::(Some)?Util\\))
Provides:       perl(Params::SomeUtil) = %{version}

%description
Params::SomeUtil provides a basic set of importable functions that makes
checking parameters much easier. This module is a fork of version 1.07 of
Params::Util with some additional bug fixes.

%prep
%oreon_sha256
%autosetup -n Params-SomeUtil-%{version}

%build
perl Makefile.PL INSTALLDIRS=vendor NO_PACKLIST=1 NO_PERLLOCAL=1
%make_build

%install
%make_install
find %{buildroot} -type f -name '*.bs' -empty -delete
%{_fixperms} -c %{buildroot}
%oreon_autosplit nodevel

%check
unset PERL_PARAMS_UTIL_PP
unset PERL_PARAMS_SOMEUTIL_PP
unset PUREPERL_ONLY
make test

%oreon_files
%license LICENSE
%doc Changes README

%changelog
%autochangelog
