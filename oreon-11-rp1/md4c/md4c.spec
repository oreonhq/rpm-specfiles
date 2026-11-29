# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 353c346f376b87c954a13f3415ede2d51264cc61dc5abcd38ff1d2aa0d059b9e

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           md4c
Version:        0.5.3
Release:        1%{?dist}
Summary:        Markdown parser C library
License:        MIT
URL:            https://github.com/mity/md4c
Source0:        %{url}/archive/refs/tags/release-%{version}.tar.gz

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
%autosetup -n md4c-release-%{version} -p1

%build
%cmake \
  -DBUILD_SHARED_LIBS=ON \
  -DBUILD_MD2HTML_EXECUTABLE=ON
%cmake_build

%install
%cmake_install

%ldconfig_scriptlets

%files
%license LICENSE.md
%doc README.md
%{_bindir}/md2html
%{_libdir}/libmd4c.so.0*
%{_libdir}/libmd4c-html.so.0*
%{_mandir}/man1/md2html.1*

%files devel
%{_includedir}/md4c.h
%{_includedir}/md4c-html.h
%{_libdir}/libmd4c.so
%{_libdir}/libmd4c-html.so
%{_libdir}/pkgconfig/md4c.pc
%{_libdir}/pkgconfig/md4c-html.pc
%{_libdir}/cmake/md4c/

%changelog
%autochangelog
