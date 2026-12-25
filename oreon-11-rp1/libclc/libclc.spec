# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash fb50b1eac93ddeb3aa8dab4cfe324dff74f4a9c2bdee6160c9e36188f8d06a6e

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name:           libclc
Version:        23.1.5
Release:        1%{?dist}
Summary:        OpenCL C programming language library for LLVM
License:        Apache-2.0 WITH LLVM-exception
URL:            https://libclc.llvm.org/
Source0:        https://github.com/llvm/llvm-project/releases/download/llvmorg-%{version}/llvm-project-%{version}.src.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  llvm-devel = %{version}
BuildRequires:  python3
BuildRequires:  spirv-llvm-translator
BuildRequires:  spirv-tools

Provides:       pkgconfig(libclc) = %{version}

%description
libclc is an open source implementation of the library requirements of
the OpenCL C programming language.

%prep
%oreon_sha256
%autosetup -n llvm-project-%{version}.src -p1

%build
cd libclc
%cmake -DCMAKE_BUILD_TYPE=Release \
    -DLLVM_DIR=%{_libdir}/cmake/llvm \
    -DLLVM_DEFAULT_TARGET_TRIPLE="spirv64-unknown-unknown"
%cmake_build

%install
cd libclc
%cmake_install

%files
%license libclc/LICENSE.TXT
%{_datadir}/clc
%{_datadir}/pkgconfig/libclc.pc

%changelog
%autochangelog
