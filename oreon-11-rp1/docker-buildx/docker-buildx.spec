# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2f2069554305c9659dd4a2b4eb10c7aeab97e52e89cfeeda07f0c0c43d19ee80
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name:           docker-buildx
Version:        0.31.1
Release:        1%{?dist}
Summary:        Docker CLI plugin for extended build capabilities with BuildKit
License:        Apache-2.0
URL:            https://github.com/docker/buildx
Source0:        https://github.com/docker/buildx/archive/v%{version}/buildx-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  golang

%description
Buildx is a Docker CLI plugin for extended build capabilities with BuildKit.

%prep
%oreon_sha256
%autosetup -n buildx-%{version} -p1

%build
GOFLAGS="-mod=vendor" go build \
    -ldflags "-X github.com/docker/buildx/version.Version=%{version}" \
    -o docker-buildx ./cmd/buildx

%install
install -D -p -m 0755 docker-buildx %{buildroot}%{_libexecdir}/docker/cli-plugins/docker-buildx

%files
%license LICENSE
%doc README.md
%{_libexecdir}/docker/cli-plugins/docker-buildx

%changelog
%autochangelog
