# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 15a36f0a88e90704126d2d523a9704c4cab2439a4a19c9ac23961b31c2a311c6
%global source1_hash 588b17c8848bb055468f81dc25a171087691af3b2bfd96d789485b517370c465
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name:           containernetworking-plugins
Version:        1.10.0
Release:        1%{?dist}
Summary:        Standard CNI network plugins for containers
License:        Apache-2.0
URL:            https://github.com/containernetworking/plugins
Source0:        https://github.com/containernetworking/plugins/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:        https://tarballs.oreonhq.com/%{name}-%{version}-vendor.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  golang

%description
Standard Container Network Interface (CNI) networking plugins maintained
by the CNI team.

%prep
%oreon_sha256
%autosetup -n plugins-%{version} -p1
tar -xf %{SOURCE1}

%build
GOFLAGS="-mod=vendor" ./build_linux.sh

%install
install -d -m 0755 %{buildroot}%{_libexecdir}/cni
install -p -m 0755 bin/* %{buildroot}%{_libexecdir}/cni/
%oreon_autosplit nodevel

%oreon_files
%license LICENSE
%doc README.md

%changelog
%autochangelog
