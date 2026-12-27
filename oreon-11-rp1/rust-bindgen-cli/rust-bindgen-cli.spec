# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5622e043625b6d1f32c84f53699690a44d1419e657879de26eb252699f5ebb7c
%global source1_hash d65c64039d4c2a14e67c1770d9d2266b3c02749b90ebceb86f57aa2214d18690
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

%global crate bindgen-cli

Name: rust-bindgen-cli
Version: 0.73.2
Release: 1%{?dist}
Summary: Generates Rust FFI bindings to C and C++ libraries
License: BSD-3-Clause AND Apache-2.0 AND ISC AND MIT AND Unicode-3.0 AND (Apache-2.0 OR MIT) AND (Unlicense OR MIT)
URL: https://crates.io/crates/bindgen-cli
Source0: https://crates.io/api/v1/crates/bindgen-cli/%{version}/download#/bindgen-cli-%{version}.crate
Source1: https://tarballs.oreonhq.com/bindgen-cli-%{version}-vendor.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: rustc
BuildRequires: cargo
BuildRequires: pkgconf
BuildRequires: clang
BuildRequires: clang-devel
BuildRequires: clang-libs

%description
bindgen automatically generates Rust FFI bindings to C and C++ libraries.

%package -n %{crate}
Summary: Generates Rust FFI bindings to C and C++ libraries
Provides: bindgen = %{version}-%{release}
Obsoletes: bindgen < 0.61
Requires: clang-libs

%description -n %{crate}
bindgen automatically generates Rust FFI bindings to C and C++ libraries.
This package ships the bindgen command line tool, which loads libclang at
runtime.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -n %{crate}-%{version} -p1
tar -xf %{SOURCE1}

%build
%oreon_cargo_prep vendor
%oreon_cargo_build

%install
install -D -p -m 755 target/release/bindgen %{buildroot}%{_bindir}/bindgen
%oreon_autosplit \
  nodevel \
  opt:%{crate}:/*

%check
%oreon_cargo_test

%oreon_files -n %{crate}
%license LICENSE
%doc README.md

%changelog
%autochangelog
