# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7f2c8aa42e8c416326573e3b77f4c9984917d037a2158d24123f88d412956680

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           exfatprogs
Version:        1.4.5
Release:        1%{?dist}
Summary:        Userspace utilities for exFAT filesystems
License:        GPL-2.0-only
URL:            https://github.com/exfatprogs/exfatprogs
Source0:        https://github.com/exfatprogs/exfatprogs/archive/refs/tags/%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  make
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(blkid)

%description
Utilities for formatting and repairing exFAT filesystems.

%prep
%oreon_sha256
%autosetup -p1

%build
autoreconf -vif
%configure --enable-shared=yes --enable-static=no
%make_build

%install
%make_install
%oreon_filelist

%oreon_files
%license COPYING
%doc README.md

%changelog
%autochangelog
