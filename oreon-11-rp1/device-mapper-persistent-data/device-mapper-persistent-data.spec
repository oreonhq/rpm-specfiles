# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d97c86d9815c3c2a5d6d37b6915e20b73c404f9ce90153bd0e662598f09e83e3
%global source1_hash 86de71371d564139d39d0ca800a39f96bf106c3b31cf48b240427fa8af81ea05

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           device-mapper-persistent-data
Version:        1.3.5
Release:        1%{?dist}
Summary:        Device-mapper persistent data tools
License:        GPL-3.0-only
URL:            https://github.com/jthornber/thin-provisioning-tools
Source0:        https://github.com/jthornber/thin-provisioning-tools/archive/refs/tags/v%{version}.tar.gz#/thin-provisioning-tools-%{version}.tar.gz
Source1:        thin-provisioning-tools-%{version}-vendor.tar.xz

Provides:       thin-provisioning-tools = %{version}-%{release}

BuildRequires:  oreon-rpm-macros
BuildRequires:  cargo
BuildRequires:  rust
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  device-mapper-devel
BuildRequires:  systemd-devel

%description
A suite of tools for manipulating the metadata of the dm-thin, dm-cache
and dm-era device-mapper targets.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -p1 -n thin-provisioning-tools-%{version}
tar -xf %{SOURCE1}

%build
%oreon_cargo_prep vendor
%oreon_cargo_build

%install
%make_install PDATA_TOOLS=target/release/pdata_tools STRIP=true
%oreon_autosplit

%check
%oreon_cargo_test

%oreon_files
%license COPYING
%doc README.md

%changelog
%autochangelog
