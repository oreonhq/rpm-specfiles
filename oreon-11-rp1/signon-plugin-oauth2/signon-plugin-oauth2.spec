# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global commit d759439066f0a34e5ad352ebab0b3bb2790d429e
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global source0_hash e27678964563cbb64d9bd4088c4c7876bb2202c8e7af8ea77d8f27c578a8d6e4

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           signon-plugin-oauth2
Version:        0.25^20210102git%{shortcommit}
Release:        1%{?dist}
Summary:        OAuth 1.0 and 2.0 plugin for signond
License:        LGPL-2.1-only
URL:            https://gitlab.com/accounts-sso/signon-plugin-oauth2
Source0:        https://gitlab.com/accounts-sso/signon-plugin-oauth2/-/archive/%{commit}/signon-plugin-oauth2-%{commit}.tar.gz
Patch0:         qt6.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  qt6-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  qt6-qtbase-devel
BuildRequires:  signond-devel
BuildRequires:  make

%description
A signond plugin that implements the OAuth 1.0 and OAuth 2.0 authentication methods.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(signon-oauth2plugin) = 0.25

%description devel
Headers and the pkg-config file for signon-plugin-oauth2.

%prep
%oreon_sha256
%autosetup -n signon-plugin-oauth2-%{commit} -p1

%build
%qmake_qt6 PREFIX=%{_prefix} LIBDIR=%{_libdir}
%make_build

%install
%make_install INSTALL_ROOT=%{buildroot}
rm -f %{buildroot}%{_bindir}/signon-oauth2plugin-tests
rm -rf %{buildroot}%{_datadir}/signon-oauth2plugin-tests

%files
%license COPYING
%doc README.md
%{_libdir}/signon/liboauth2plugin.so

%files devel
%{_includedir}/signon-plugins/oauth1data.h
%{_includedir}/signon-plugins/oauth2data.h
%{_libdir}/pkgconfig/signon-oauth2plugin.pc

%changelog
%autochangelog
