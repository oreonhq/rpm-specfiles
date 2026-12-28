# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 47d6dae52c7fff35cf9e41d465c57626564c8ba58447b4ef345901977f63ac8a
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name:           docker-cli
Version:        29.3.0
Release:        2%{?dist}
Summary:        The Docker command-line interface
License:        Apache-2.0
URL:            https://github.com/docker/cli
Source0:        https://github.com/docker/cli/archive/v%{version}/cli-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  golang
BuildRequires:  gcc
BuildRequires:  make

Requires:       docker-engine
Requires:       containerd
Provides:       docker = %{version}-%{release}
Recommends:     docker-buildx
Recommends:     docker-compose

%description
Docker is an open-source project to automate the deployment of applications
as portable, self-sufficient containers. This package provides the Docker CLI.

%prep
%oreon_sha256
%autosetup -n cli-%{version} -p1

%build
export GOPATH=%{_builddir}/go
mkdir -p ${GOPATH}/src/github.com/docker
ln -sfn "$(pwd)" ${GOPATH}/src/github.com/docker/cli
export DISABLE_WARN_OUTSIDE_CONTAINER=1
export VERSION=%{version}
export GITCOMMIT=v%{version}
export CGO_ENABLED=0
./scripts/build/binary

%install
install -D -p -m 0755 build/docker %{buildroot}%{_bindir}/docker

%files
%license LICENSE
%doc README.md
%{_bindir}/docker

%changelog
%autochangelog
