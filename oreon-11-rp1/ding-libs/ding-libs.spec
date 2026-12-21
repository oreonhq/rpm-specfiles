# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5df2f202f892b4c1a6caf87f0056398a8288b281da9d7e65cd7637978ec20ef3

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           ding-libs
Version:        0.7.0
Release:        1%{?dist}
Summary:        Helper libraries for SSSD
License:        LGPL-3.0-or-later AND GPL-3.0-or-later
URL:            https://github.com/SSSD/ding-libs
Source0:        https://github.com/SSSD/ding-libs/releases/download/%{version}/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  gettext

%description
A set of utility libraries used by SSSD, including libcollection, libdhash,
libini_config, libpath_utils, libref_array, and libbasicobjects.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       libcollection-devel = %{version}-%{release}
Provides:       libdhash-devel = %{version}-%{release}
Provides:       libini_config-devel = %{version}-%{release}
Provides:       libpath_utils-devel = %{version}-%{release}
Provides:       libref_array-devel = %{version}-%{release}
Provides:       libbasicobjects-devel = %{version}-%{release}

%description devel
Development files for %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure --disable-static
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
%oreon_autosplit

%ldconfig_scriptlets

%oreon_files
%license COPYING COPYING.LESSER

%oreon_files devel

%changelog
%autochangelog
