# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 43ce0f02ecdcdc723b2475575563ddb192e988c886d368260bc0a63aee3ac400
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: unifdef
Version: 2.12
Release: 1%{?dist}
Summary: Selectively remove C preprocessor conditionals
License: BSD-2-Clause AND BSD-3-Clause
URL: https://dotat.at/prog/unifdef/
Source0: https://dotat.at/prog/unifdef/unifdef-%{version}.tar.xz
Patch0: unifdef-fix-fgets-size-1.patch
Patch1: unifdef-no-constexpr-keyword.patch

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
%endif

%description
The unifdef utility selectively processes conditional C preprocessor #if and
#ifdef directives. It removes from a file both the directives and the
additional text that they delimit, while otherwise leaving the file alone.

%prep
%oreon_sha256
%autosetup -p1
rm -rf FreeBSD/

%build
%oreon_make

%install
%oreon_make_install prefix=%{_prefix}
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license COPYING
