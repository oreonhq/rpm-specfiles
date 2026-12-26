# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 87336eba53b4acfe917424ab5d500d2b0054d9f5148d35c2273ccf2cfb712f0d

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           nasm
Version:        3.02
Release:        1%{?dist}
Summary:        The Netwide Assembler
License:        BSD-2-Clause
URL:            https://www.nasm.us/
Source0:        https://www.nasm.us/pub/nasm/releasebuilds/%{version}/nasm-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  perl-interpreter
BuildRequires:  perl(File::Compare)
BuildRequires:  perl(File::Copy)

%description
NASM is the Netwide Assembler, an 80x86 and x86-64 assembler.

%prep
%oreon_sha256
%autosetup

%build
%configure
%make_build

%install
%make_install

%check
%make_build test

%files
%license LICENSE
%doc AUTHORS CHANGES README.md
%{_bindir}/nasm
%{_bindir}/ndisasm
%{_mandir}/man1/nasm.1*
%{_mandir}/man1/ndisasm.1*

%changelog
%autochangelog
