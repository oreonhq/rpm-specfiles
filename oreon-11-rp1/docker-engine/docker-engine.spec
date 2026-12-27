# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ac591291294da599e824f91d6a21a43bf93503b8ab608faa198899b3f973d7c5
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name:           docker-engine
Version:        29.3.0
Release:        2%{?dist}
Summary:        The open-source application container engine
License:        Apache-2.0
URL:            https://github.com/moby/moby
Source0:        https://github.com/moby/moby/archive/docker-v%{version}/moby-docker-v%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  golang
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  nftables-devel
BuildRequires:  systemd-rpm-macros

Requires:       containerd
Requires:       runc
Requires:       tini
Requires:       pigz
Requires:       iptables
Requires:       docker-cli
Requires(pre):  shadow-utils

%description
Docker is an open-source project to automate the deployment of applications
as portable, self-sufficient containers. This package provides the dockerd
daemon and systemd unit files.

%prep
%oreon_sha256
%autosetup -n moby-docker-v%{version} -p1

%build
export GOPATH=%{_builddir}/go
export VERSION=%{version}
export DOCKER_GITCOMMIT=docker-v%{version}
export AUTO_GOPATH=1
./hack/make.sh dynbinary

%install
install -D -p -m 0755 bundles/dynbinary-daemon/dockerd %{buildroot}%{_bindir}/dockerd
install -D -p -m 0755 bundles/dynbinary-daemon/docker-proxy %{buildroot}%{_bindir}/docker-proxy
install -D -p -m 0644 contrib/init/systemd/docker.service %{buildroot}%{_unitdir}/docker.service
install -D -p -m 0644 contrib/init/systemd/docker.socket %{buildroot}%{_unitdir}/docker.socket

%pre
getent group docker >/dev/null || groupadd -r docker

%post
%systemd_post docker.service docker.socket

%preun
%systemd_preun docker.service docker.socket

%postun
%systemd_postun_with_restart docker.service docker.socket

%files
%license LICENSE
%doc README.md
%{_bindir}/dockerd
%{_bindir}/docker-proxy
%{_unitdir}/docker.service
%{_unitdir}/docker.socket

%changelog
%autochangelog
