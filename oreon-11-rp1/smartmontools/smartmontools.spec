# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 690b83ca331378da9ea0d9d61008c4b22dde391387b9bbad7f29387f2595f76e
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           smartmontools
Version:        7.5
Release:        1%{?dist}
Summary:        Utilities for SMART-enabled drives
License:        GPL-2.0-or-later
URL:            https://www.smartmontools.org
Source0:        https://downloads.sourceforge.net/smartmontools/smartmontools-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  libcap-ng-devel
BuildRequires:  kernel-headers
BuildRequires:  systemd-devel

%description
The smartmontools package contains two utility programs, smartctl and smartd,
to control and monitor the SMART system built into most modern ATA and SCSI
hard disks and solid-state drives.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_configure \
    --with-scriptpath=/usr/local/bin:/usr/bin
%oreon_make

%install
%oreon_make_install
%oreon_autosplit

%oreon_files
%license COPYING
%doc AUTHORS NEWS README
%{_datadir}/smartmontools/drivedb.h

%changelog
%autochangelog
