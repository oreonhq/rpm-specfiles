# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ab9f897a90fb36cfc34e5b67221e55ab0e3119b3512de8e31029d376c6bab870

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap


Name:           editorconfig
Version:        0.12.10
Release:        1%{?dist}
Summary:        EditorConfig core C library
License:        BSD-2-Clause
URL:            https://editorconfig.org
Source0:        https://github.com/editorconfig/editorconfig-core-c/archive/v%{version}/editorconfig-core-c-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  pkgconf
BuildRequires:  pcre2-devel

%description
A library and command-line tool for EditorConfig, which helps maintain consistent coding styles across editors.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(EditorConfig) = %{version}
Provides:       pkgconfig(editorconfig) = %{version}

%description devel
Headers, CMake config, and the pkg-config file for editorconfig.

%prep
%oreon_sha256
%autosetup -n editorconfig-core-c-%{version} -p1

%build
%cmake
%cmake_build

%install
%cmake_install


%ldconfig_scriptlets

%files
%license LICENSE
%doc README.md CHANGELOG
%{_bindir}/editorconfig
%{_libdir}/libeditorconfig.so.0*

%files devel
%{_includedir}/editorconfig/
%{_libdir}/libeditorconfig.so
%{_libdir}/pkgconfig/editorconfig.pc
%{_libdir}/cmake/EditorConfig/

%changelog
%autochangelog
