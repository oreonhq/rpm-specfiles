# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1c646875d0aa8799133184ed57cf79ff24bdefe8c8820470602a9d3d6d9192b8
%global bootstrap_amd64_hash 2b2cfc7148493da5e73981bffbf3353af381d5f93e789c82c79aff64962eb556
%global bootstrap_arm64_hash 9d89a3ea57d141c2b22d70083f2c8459ba3890f2d9e818e7e933b75614936565

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}
%global __requires_exclude_from ^%{_prefix}/lib/golang/(src|test|misc|api|doc)/
%global __provides_exclude_from ^%{_prefix}/lib/golang/(src|test|misc|api|doc)/

Name:           golang
Version:        1.26.3
Release:        2%{?dist}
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
