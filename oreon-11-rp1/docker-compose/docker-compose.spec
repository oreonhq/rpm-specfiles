# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5ed75d95a0aface6495a2aefc0a46c1fb56d0889abdf0840dc02c372a2ae7430
%global source1_hash 56a9fae9c8368db150fca6bbc70bd390d1a57ce694aaf06df3be61cbd3179383
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name:           docker-compose
Version:        5.8.1
Release:        1%{?dist}
Summary:        Define and run multi-container applications with Docker
License:        Apache-2.0
URL:            https://github.com/docker/compose
Source0:        https://github.com/docker/compose/archive/v%{version}/compose-%{version}.tar.gz
Source1:        https://tarballs.oreonhq.com/compose-%{version}-vendor.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  golang

%description
Docker Compose is a tool for running multi-container applications on Docker
defined using the Compose file format.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -n compose-%{version} -p1
tar -xf %{SOURCE1}

%build
GOFLAGS="-mod=vendor" go build \
    -ldflags "-X github.com/docker/compose/v2/internal.Version=%{version}" \
    -o docker-compose ./cmd

%install
install -D -p -m 0755 docker-compose %{buildroot}%{_libexecdir}/docker/cli-plugins/docker-compose

%files
%license LICENSE
%doc README.md
%{_libexecdir}/docker/cli-plugins/docker-compose

%changelog
%autochangelog
