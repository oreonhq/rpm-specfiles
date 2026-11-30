# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4821c769370a6489b6a37814f16f3769eee0f2e733a5c129d5d99e2515a95c2b
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: tomlplusplus
Version: 3.5.1
Release: 1%{?dist}
Summary: Header-only TOML parser and serializer for C++17
License: MIT
URL: https://github.com/marzer/tomlplusplus
Source0: https://github.com/marzer/tomlplusplus/archive/v3.5.1/tomlplusplus-3.5.1.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
%endif

%description
toml++ is a TOML config file parser and serializer for C++17 and later.

%prep
%oreon_sha256
%autosetup -n tomlplusplus-3.5.1 -p1

%build
%oreon_meson
%oreon_meson_build

%install
%oreon_meson_install
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license LICENSE
