# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 8356bac2cafd2f31f39bf1ad373cef8448cab08b817aeaee5c526d54e81c3c5a

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libbytesize
Version:        2.12
Release:        1%{?dist}
Summary:        Library for operations with sizes in bytes
License:        LGPL-2.1-or-later
URL:            https://github.com/storaged-project/libbytesize
Source0:        https://github.com/storaged-project/libbytesize/releases/download/%{version}/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  automake
BuildRequires:  autoconf
BuildRequires:  libtool
BuildRequires:  gettext
BuildRequires:  pkgconf
BuildRequires:  python3-devel
BuildRequires:  gmp-devel
BuildRequires:  mpfr-devel
BuildRequires:  pcre2-devel

%description
A library providing a C interface for common operations with sizes in bytes.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       gmp-devel
Requires:       mpfr-devel

%description devel
Development files for %{name}.

%package -n python3-bytesize
Summary:        Python 3 bindings for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n python3-bytesize
Python 3 bindings for %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure --disable-static --without-gtk-doc
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
%oreon_autosplit \
  python3-bytesize:%{python3_sitearch}/*

%ldconfig_scriptlets

%oreon_files
%license LICENSE

%oreon_files devel

%oreon_files -n python3-bytesize

%changelog
%autochangelog
