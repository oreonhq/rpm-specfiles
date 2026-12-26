# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d1fda591467cdf06f61ccf977cafca726c23a383445cbf3c41c1ba2457d6af17
%global debug_package %{nil}

Name: tomlplusplus
Version: 3.5.2
Release: 1%{?dist}
Summary: Header-only TOML parser and serializer for C++17
License: MIT
URL: https://github.com/marzer/tomlplusplus
Source0: https://github.com/marzer/tomlplusplus/archive/v%{version}/tomlplusplus-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build

%description
toml++ is a TOML config file parser and serializer for C++17 and later.

%prep
%oreon_sha256
%autosetup -n tomlplusplus-%{version} -p1

%build
%oreon_meson
%oreon_meson_build

%install
%oreon_meson_install
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license LICENSE
