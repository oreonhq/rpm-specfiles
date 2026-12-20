# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7d182e498289ab39b257da6780d562e415377107f50358ee5b55b8cfe40b1e33

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           iw
Version:        6.17
Release:        1%{?dist}
Summary:        nl80211 based CLI configuration utility for wireless devices
License:        ISC
URL:            https://wireless.docs.kernel.org/en/latest/en/users/documentation/iw.html
Source0:        https://www.kernel.org/pub/software/network/iw/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  gzip
BuildRequires:  libnl3-devel
Requires:       wireless-regdb

%description
iw is a nl80211 based CLI configuration utility for wireless devices.

%prep
%oreon_sha256
%autosetup -p1

%build
%set_build_flags
export LDFLAGS="$LDFLAGS -Wl,-z,nostart-stop-gc"
%make_build CC="%{__cc}" SBINDIR=%{_sbindir} V=1

%install
%make_install SBINDIR=%{_sbindir} MANDIR=%{_mandir}
%oreon_autosplit

%oreon_files
%license COPYING
%doc README

%changelog
%autochangelog
