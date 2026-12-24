# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ca3a5b57e2c01759f5a00ad2a578d034c5370fae9aa7a6c3af5648b2fc802a92
%global source1_hash 75e4683a12281cfe9d4a0ab7f740bc75e60e1a92a41a8bfb179719995211ea7d
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name:           go-md2man
Version:        2.0.7
Release:        1%{?dist}
Summary:        Markdown to manpage converter written in Go
License:        MIT
URL:            https://github.com/cpuguy83/go-md2man
Source0:        https://github.com/cpuguy83/go-md2man/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:        %{name}-%{version}-vendor.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  golang

%description
go-md2man is a golang tool using blackfriday to process markdown into
man pages.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -p1
tar -xf %{SOURCE1}

%build
GOFLAGS="-mod=vendor" go build -o go-md2man .
./go-md2man -in=go-md2man.1.md -out=go-md2man.1

%install
install -D -p -m 0755 go-md2man %{buildroot}%{_bindir}/go-md2man
install -D -p -m 0644 go-md2man.1 %{buildroot}%{_mandir}/man1/go-md2man.1

%files
%license LICENSE.md
%doc README.md
%{_bindir}/go-md2man
%{_mandir}/man1/go-md2man.1*

%changelog
%autochangelog
