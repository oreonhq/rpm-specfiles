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

Requires:       coreutils
Requires:       curl
Requires:       diffutils
Requires:       gawk
Requires:       grep
Requires:       python3
Requires:       rpm-build
Requires:       sed

%description
This package contains scripts and (X)Emacs support files to aid in
development of RPM packages. Includes spectool, rpmdev-setuptree,
rpmdev-vercmp, rpmdev-bumpspec, and related tools.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure
%make_build

%install
%make_install

%files
%license COPYING
%doc README NEWS
%{_bindir}/rpmdev-*
%{_bindir}/spectool
%{_bindir}/rpmargs
%{_bindir}/rpmelfsym
%{_bindir}/rpmfile
%{_bindir}/rpminfo
%{_bindir}/rpmpeek
%{_bindir}/rpmsodiff
%{_bindir}/rpmsoname
%{_datadir}/rpmdevtools
%{_mandir}/man1/*
%{_mandir}/man8/*
%{_sysconfdir}/bash_completion.d/*

%changelog
%autochangelog
