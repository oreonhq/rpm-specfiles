# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 34bd82d47e981940751619c9cc44c095bb90bfcaf8d71865cbb822c37690a764
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name:           containernetworking-plugins
Version:        1.9.1
Release:        1%{?dist}
Summary:        Standard CNI network plugins for containers
License:        Apache-2.0
URL:            https://github.com/containernetworking/plugins
Source0:        https://github.com/containernetworking/plugins/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  golang

%description
Standard Container Network Interface (CNI) networking plugins maintained
by the CNI team.

%prep
%oreon_sha256
%autosetup -n plugins-%{version} -p1

%build
GOFLAGS="-mod=vendor" ./build_linux.sh

%install
install -d -m 0755 %{buildroot}%{_libexecdir}/cni
install -p -m 0755 bin/* %{buildroot}%{_libexecdir}/cni/

%files
%license LICENSE
%doc README.md
%{_libexecdir}/cni/*

%changelog
%autochangelog
