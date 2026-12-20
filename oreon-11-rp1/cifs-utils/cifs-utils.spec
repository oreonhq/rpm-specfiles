# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9f3750f402520b15c2c8eb52fd485df6ea77e5e66fe5e39ce8ac4386c32c0296

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           cifs-utils
Version:        7.9
Release:        1%{?dist}
Summary:        Utilities for doing and managing mounts of the Linux CIFS filesystem
License:        GPL-3.0-or-later
URL:            https://wiki.samba.org/index.php/LinuxCIFS_utils
Source0:        https://download.samba.org/pub/linux-cifs/cifs-utils/%{name}-%{version}.tar.bz2

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  pkgconf
BuildRequires:  keyutils-libs-devel
BuildRequires:  krb5-devel
BuildRequires:  libcap-ng-devel
BuildRequires:  libtalloc-devel
BuildRequires:  libwbclient-devel
BuildRequires:  pam-devel
BuildRequires:  python3-docutils
BuildRequires:  systemd-devel
Requires:       keyutils

%description
Utilities for doing and managing mounts of the Linux CIFS filesystem.

%package devel
Summary:        Files needed for building plugins for cifs-utils
Requires:       %{name} = %{version}-%{release}

%description devel
Header files for building ID mapping plugins for cifs-utils.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure \
  --enable-cifsacl \
  --enable-cifsidmap
%make_build

%install
%make_install ROOTSBINDIR=%{_sbindir}
%oreon_autosplit

%oreon_files
%license COPYING

%oreon_files devel

%changelog
%autochangelog
