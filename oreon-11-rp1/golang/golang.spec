# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 72b8bac669666b1a72706f0703babf8936f316183afd4cdc479adb2a59b34779
%global bootstrap_amd64_hash 174b28eaedab04ef98bf14ee72d24122d14f66fcde618c76028b61d9f88fff91
%global bootstrap_arm64_hash 6646f0fca41f88090aef3ebbfc2b93a80b33c329f16f8a140302809eea0ebbdb

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}
%global __requires_exclude_from ^%{_prefix}/lib/golang/(src|test|misc|api|doc)/
%global __provides_exclude_from ^%{_prefix}/lib/golang/(src|test|misc|api|doc)/

Name:           golang
Version:        1.27.5
Release:        1%{?dist}
Summary:        The Go Programming Language
License:        BSD-3-Clause
URL:            https://go.dev/
Source0:        https://go.dev/dl/go%{version}.src.tar.gz
Source1:        https://go.dev/dl/go%{version}.linux-amd64.tar.gz
Source2:        https://go.dev/dl/go%{version}.linux-arm64.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  glibc-devel

ExclusiveArch:  x86_64 aarch64

%description
The Go Programming Language.

%prep
%oreon_sha256
%ifarch x86_64
echo '%{bootstrap_amd64_hash}  %{SOURCE1}' | sha256sum -c -
%endif
%ifarch aarch64
echo '%{bootstrap_arm64_hash}  %{SOURCE2}' | sha256sum -c -
%endif
%autosetup -n go -p1

mkdir -p %{_builddir}/go-bootstrap
%ifarch x86_64
tar -xzf %{SOURCE1} -C %{_builddir}/go-bootstrap --strip-components=1
%endif
%ifarch aarch64
tar -xzf %{SOURCE2} -C %{_builddir}/go-bootstrap --strip-components=1
%endif

%build
export GOROOT_BOOTSTRAP=%{_builddir}/go-bootstrap
export GOROOT_FINAL=%{_prefix}/lib/golang
export CGO_ENABLED=1
cd src
./make.bash

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/golang
cp -a api bin doc lib misc pkg src VERSION go.env %{buildroot}%{_prefix}/lib/golang/
install -d -m 0755 %{buildroot}%{_bindir}
ln -s ../lib/golang/bin/go %{buildroot}%{_bindir}/go
ln -s ../lib/golang/bin/gofmt %{buildroot}%{_bindir}/gofmt

%files
%license LICENSE PATENTS
%doc README.md
%{_bindir}/go
%{_bindir}/gofmt
%{_prefix}/lib/golang

%changelog
%autochangelog
