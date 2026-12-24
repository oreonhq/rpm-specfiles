# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash eb872b4f0e1f0ebe59c9f7bd8c506c4204893ba6a8492de31df416f0d5170fd0
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           pigz
Version:        2.8
Release:        1%{?dist}
Summary:        Parallel implementation of gzip
License:        Zlib
URL:            https://zlib.net/pigz/
Source0:        https://zlib.net/pigz/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  zlib-devel

%description
pigz, which stands for parallel implementation of gzip, is a fully
functional replacement for gzip that exploits multiple processors and
multiple cores to the hilt when compressing data.

%prep
%oreon_sha256
%autosetup -p1

%build
%make_build CC="%{__cc}" CFLAGS="%{optflags}" LDFLAGS="%{?__global_ldflags}"

%install
install -D -p -m 0755 pigz %{buildroot}%{_bindir}/pigz
ln -s pigz %{buildroot}%{_bindir}/unpigz
install -D -p -m 0644 pigz.1 %{buildroot}%{_mandir}/man1/pigz.1
ln -s pigz.1 %{buildroot}%{_mandir}/man1/unpigz.1

%check
make test

%files
%license README
%{_bindir}/pigz
%{_bindir}/unpigz
%{_mandir}/man1/pigz.1*
%{_mandir}/man1/unpigz.1*

%changelog
%autochangelog
