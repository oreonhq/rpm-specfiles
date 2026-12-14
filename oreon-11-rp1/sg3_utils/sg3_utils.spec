# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4215e7876e786dcdbf5ae14a7c0b9549b7817cdf6f5ce0debe1d1674e0d1c900
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           sg3_utils
Version:        1.49
Release:        1%{?dist}
Summary:        Generic SCSI utilities
License:        BSD-2-Clause AND GPL-2.0-or-later
URL:            https://sg.danny.cz/sg/sg3_utils.html
Source0:        http://sg.danny.cz/sg/p/sg3_utils-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  kernel-headers

%description
Collection of tools for SCSI devices that use the Linux SCSI generic (sg)
interface. It includes utilities to copy data based on dd syntax and
semantics, check INQUIRY data and associated pages, check mode and log pages,
spin up and down disks, run self tests and various other functions.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers and the library for developing applications that use libsgutils.

%prep
%oreon_sha256
%autosetup -p1
autoreconf -fi

%build
%oreon_configure --disable-static
%oreon_make

%install
%oreon_make_install
%oreon_autosplit

%oreon_files
%license BSD_LICENSE COPYING
%doc ChangeLog COVERAGE CREDITS README README.sg_start

%oreon_files devel

%changelog
%autochangelog
