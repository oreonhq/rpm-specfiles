# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4d151298125a81da3b2efa2e0eed8bdb7a9318569804e4fa4d7a2375ab83ef70

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           md4c
Version:        0.6.0
Release:        1%{?dist}
Summary:        Markdown parser C library
License:        MIT
URL:            https://github.com/mity/md4c
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc

%description
MD4C is a Markdown parser implemented in C, with a CommonMark and GitHub
Flavored Markdown compatible HTML renderer and the md2html converter.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(md4c) = %{version}
Provides:       pkgconfig(md4c-html) = %{version}
Provides:       cmake(md4c) = %{version}

%description devel
Headers, pkg-config files, and CMake config for md4c.

%prep
%oreon_sha256
%autosetup -n md4c-%{version} -p1

%build
%cmake \
  -DBUILD_SHARED_LIBS=ON \
  -DBUILD_MD2HTML_EXECUTABLE=ON
%cmake_build

%install
%cmake_install
%oreon_autosplit

%ldconfig_scriptlets

%oreon_files
%license LICENSE.md
%doc README.md

%oreon_files devel

%changelog
%autochangelog
