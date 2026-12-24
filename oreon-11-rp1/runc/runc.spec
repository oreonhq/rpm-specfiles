# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9e1dcd513e28fac99e7b47fec38ce4f1969a9a9693b80619e9009286e2d0d584
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name:           runc
Version:        1.4.2
Release:        1%{?dist}
Summary:        CLI tool for spawning and running OCI containers
License:        Apache-2.0
URL:            https://github.com/opencontainers/runc
Source0:        https://github.com/opencontainers/runc/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  golang
BuildRequires:  go-md2man
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  libseccomp-devel
BuildRequires:  pkgconf

Provides:       oci-runtime = %{version}-%{release}

%description
runc is a CLI tool for spawning and running containers according to the
OCI specification.

%prep
%oreon_sha256
%autosetup -p1

%build
GOFLAGS="-mod=vendor" %make_build BUILDTAGS="seccomp selinux" runc man

%install
install -D -p -m 0755 runc %{buildroot}%{_bindir}/runc
install -d -m 0755 %{buildroot}%{_mandir}/man8
install -p -m 0644 man/man8/*.8 %{buildroot}%{_mandir}/man8/

%files
%license LICENSE
%doc README.md
%{_bindir}/runc
%{_mandir}/man8/runc*.8*

%changelog
%autochangelog
