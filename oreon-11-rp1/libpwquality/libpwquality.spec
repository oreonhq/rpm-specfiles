# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d6919e7407be27828e3f1606c308562c2aa2497a33c156864056072b3d009d62

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
Summary: A library for password generation and password quality checking
Name: libpwquality
Version:        1.5.0
Release:        1%{?dist}
URL: https://github.com/libpwquality/libpwquality/
Source0:        https://github.com/libpwquality/libpwquality/releases/download/libpwquality-%{version}/libpwquality-%{version}.tar.bz2

# Use setuptools instead of distutils
# This fixes the build with Python 3.12+
# Upstream PR: https://github.com/libpwquality/libpwquality/pull/74

# The package is BSD licensed with option to relicense as GPLv2+
# - this option is redundant as the BSD license allows that anyway.
License: BSD-3-Clause OR GPL-2.0-or-later

%global _moduledir %{_libdir}/security
%global _secconfdir %{_sysconfdir}/security

# This allows minimal installs to not drag in the big wordlist package
# but anyone doing this should be careful as it causes various
# password set/change operations to fail
Recommends: cracklib-dicts >= 2.8

BuildRequires: gcc make
BuildRequires: cracklib-devel
BuildRequires: gettext
BuildRequires: /usr/bin/pod2man
BuildRequires: pam-devel
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-setuptools
BuildRequires:  oreon-rpm-macros

%description
This is a library for password quality checks and generation
of random passwords that pass the checks.
This library uses the cracklib and cracklib dictionaries
to perform some of the checks.

%package devel
Summary: Support for development of applications using the libpwquality library
Requires: libpwquality%{?_isa} = %{version}-%{release}
Requires: pkgconfig

%description devel
Files needed for development of applications using the libpwquality
library.
See the pwquality.h header file for the API.

%package -n python3-pwquality
Summary: Python bindings for the libpwquality library
Requires: libpwquality%{?_isa} = %{version}-%{release}

%description -n python3-pwquality
This is pwquality Python module that provides Python bindings
for the libpwquality library. These bindings can be used
for easy password quality checking and generation of random
pronounceable passwords from Python applications.

%prep
%oreon_sha256

%autosetup -p1

%build
%configure \
	--with-securedir=%{_moduledir} \
	--with-pythonsitedir=%{python3_sitearch} \
	--with-python-binary=%{__python3} \
	--disable-static

%make_build

%install
%make_install

rm -f %{buildroot}%{_libdir}/*.la
rm -f %{buildroot}%{_moduledir}/*.la
mkdir %{buildroot}%{_secconfdir}/pwquality.conf.d
%oreon_autosplit \
  config:%{_secconfdir}/pwquality.conf \
  devel:%{_mandir}/man3 \
  python3-pwquality:%{python3_sitearch}

%check
# Nothing yet

%ldconfig_scriptlets

%oreon_files
%license COPYING
%doc README NEWS AUTHORS
%dir %{_moduledir}
%dir %{_secconfdir}
%dir %{_secconfdir}/pwquality.conf.d

%oreon_files devel

%oreon_files -n python3-pwquality


%changelog
%autochangelog
