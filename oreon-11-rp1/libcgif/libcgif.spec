# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 83a70a15bc2da41f081a44ebc58ee48e2e1d524a6d3fdb4a24064afa08d5ad4d
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global libname libcgif

Name:           %{libname}
Summary:        A fast and lightweight GIF encoder
Version:        0.5.4
Release:        1%{?dist}
License:        MIT
URL:            https://github.com/dloebl/cgif
Source0:        https://github.com/dloebl/cgif/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  meson >= 0.56

%description
A fast and lightweight GIF encoder that can create GIF animations and images.

%package devel
Summary:        Header files and development libraries for %{libname}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
This package contains the header files and development libraries
for %{libname}.

%prep
%oreon_sha256
%autosetup -p1 -n cgif-%{version}

%build
%meson
%meson_build

%install
%meson_install
%oreon_autosplit

%check
%meson_test

%oreon_files
%license LICENSE

%oreon_files devel
%doc README.md

%changelog
%autochangelog
