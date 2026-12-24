# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 32cc81d0a79004c10c6c30052ad96d0a8a72c7e22412aa80da1f8f4c468d3dc1
%global source1_hash 83bdfcdb94f595ba525eb869997187e9898d4201cd3c7655a19da71e7d59c125
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name:           docker-compose
Version:        5.1.1
Release:        1%{?dist}
Summary:        Define and run multi-container applications with Docker
License:        Apache-2.0
URL:            https://github.com/docker/compose
Source0:        https://github.com/docker/compose/archive/v%{version}/compose-%{version}.tar.gz
Source1:        compose-%{version}-vendor.tar.xz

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
