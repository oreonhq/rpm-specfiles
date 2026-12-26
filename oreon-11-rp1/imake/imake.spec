# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 55955527eaebe94633e4083d4fe5f2160a65fe4c6dafdee48b89fea5f1ca8a78

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: imake
Version: 1.0.11
Release: 1%{?dist}
Summary: C preprocessor interface to the make utility
License: MIT
URL: https://www.x.org/
Source0: https://www.x.org/pub/individual/util/imake-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: make
BuildRequires: pkgconfig(xproto)
BuildRequires: xorg-x11-util-macros

%description
imake is a C preprocessor interface to the make utility.

%prep
%oreon_sha256
%autosetup

%build
%configure
%make_build

%install
%make_install
%oreon_autosplit

%check
%make_build check

%oreon_files
%license COPYING
%doc ChangeLog README*

%changelog
%autochangelog
