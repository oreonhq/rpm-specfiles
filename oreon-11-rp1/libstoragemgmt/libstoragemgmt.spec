# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6418c9cd79ba54d9dde045e3ec4d784f8392f1810f023a9508d66b6b3b0ee726
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libstoragemgmt
Version:        1.12.0
Release:        1%{?dist}
Summary:        Library for storage management
License:        LGPL-2.1-or-later AND GPL-2.0-or-later
URL:            https://github.com/libstorage/libstoragemgmt
Source0:        %{url}/releases/download/%{version}/libstoragemgmt-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  python3-devel
BuildRequires:  python3-pywbem
BuildRequires:  sqlite-devel
BuildRequires:  ledmon-devel
BuildRequires:  glib2-devel
BuildRequires:  check-devel
BuildRequires:  systemd-devel
BuildRequires:  libconfig-devel
BuildRequires:  sg3_utils-devel
BuildRequires:  bash-completion
BuildRequires:  procps-ng

Requires:       python3-libstoragemgmt = %{version}-%{release}

%description
The libstoragemgmt library provides a vendor-neutral API for managing storage
arrays, storage area networks and local RAID controllers.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers and the library for developing applications that use libstoragemgmt.

%package -n python3-libstoragemgmt
Summary:        Python bindings and plugins for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       python3-pywbem

%description -n python3-libstoragemgmt
Python bindings and storage array plugins for %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_configure
%oreon_make

%install
%oreon_make_install
%oreon_autosplit \
  'python3-libstoragemgmt:%{python3_sitelib}/*' \
  'python3-libstoragemgmt:%{python3_sitearch}/*'

%oreon_files
%license COPYING.LIB
%doc README NEWS

%oreon_files devel

%oreon_files -n python3-libstoragemgmt

%changelog
%autochangelog
