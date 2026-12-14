# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 44256ddf4631ed08d816b7b8725f4b2e0f05e96b8c7ca64ee5c81449da2b6507
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           ethtool
Version:        7.2
Release:        1%{?dist}
Summary:        Utility for controlling network drivers and hardware
License:        GPL-2.0-only
URL:            https://www.kernel.org/pub/software/network/ethtool
Source0:        %{url}/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  libmnl-devel
BuildRequires:  kernel-headers

%description
This utility allows querying and changing of ethernet card settings, such as
speed, port, and autonegotiation.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_configure
%oreon_make

%install
%oreon_make_install
%oreon_autosplit

%oreon_files
%license COPYING
%doc AUTHORS NEWS README

%changelog
%autochangelog
