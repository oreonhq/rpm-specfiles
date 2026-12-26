# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 794c97afeb6e81867497b84d2ecfd42dc8c984f59fbab8282f5396419ca7cb9e

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           rpmdevtools
Version:        9.6
Release:        1%{?dist}
Summary:        RPM Development Tools
License:        GPL-2.0-or-later AND GPL-2.0-only
URL:            https://pagure.io/rpmdevtools
BuildArch:      noarch
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  help2man
BuildRequires:  make
BuildRequires:  python3-devel
BuildRequires:  python3-rpm
BuildRequires:  python3-progressbar2
BuildRequires:  python3-requests
BuildRequires:  perl-podlators

Requires:       coreutils
Requires:       curl
Requires:       diffutils
Requires:       gawk
Requires:       grep
Requires:       python3
Requires:       python3-rpm
Requires:       python3-progressbar2
Requires:       python3-requests
Requires:       rpm-build
Requires:       sed

%description
This package contains scripts and (X)Emacs support files to aid in
development of RPM packages. Includes spectool, rpmdev-setuptree,
rpmdev-vercmp, rpmdev-bumpspec, and related tools.

%prep
%oreon_sha256
%autosetup -p1
grep -lF "%{_bindir}/python " * | xargs sed -i -e "s|%{_bindir}/python |%{_bindir}/python3 |"

%build
%configure
%make_build

%install
%make_install

ln -sr %{buildroot}%{_bindir}/rpmdev-spectool %{buildroot}%{_bindir}/spectool
echo ".so man1/rpmdev-spectool.1" > %{buildroot}%{_mandir}/man1/spectool.1

%files
%license COPYING
%doc NEWS
%{_bindir}/rpmdev-*
%{_bindir}/spectool
%{_bindir}/rpmargs
%{_bindir}/rpmelfsym
%{_bindir}/rpmfile
%{_bindir}/rpminfo
%{_bindir}/rpmls
%{_bindir}/rpmpeek
%{_bindir}/rpmsodiff
%{_bindir}/rpmsoname
%{_datadir}/rpmdevtools
%{_mandir}/man1/*
%{_mandir}/man8/*
%{_sysconfdir}/bash_completion.d/*
%config(noreplace) %{_sysconfdir}/rpmdevtools/

%changelog
%autochangelog
