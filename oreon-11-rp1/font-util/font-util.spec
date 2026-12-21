# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f029ae80cdd75d89bee7f7af61c21e07982adfb9f72344a158b99f91f77ef5ed

Name: font-util
Version: 1.4.1
Release: 1%{?dist}
Summary: X.Org font utilities and maps
License: MIT
URL: https://www.x.org
Source0: https://www.x.org/releases/individual/font/font-util-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: make
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: xorg-x11-util-macros
BuildRequires: pkgconfig(xproto)

%description
font-util provides font maps and tools used to build X.Org fonts.

%package devel
Summary: Development files for %{name}
Requires: %{name} = %{version}-%{release}
%description devel
%{summary}.

%prep
%oreon_sha256
%autosetup -n font-util-%{version} -p1

%build
%configure
%make_build

%install
%make_install INSTALL="install -p"

%check
make check

%files
%license COPYING
%doc ChangeLog README.md
%{_bindir}/bdftruncate
%{_bindir}/ucs2any
%{_mandir}/man1/bdftruncate.1*
%{_mandir}/man1/ucs2any.1*
%{_datadir}/fonts/X11/util/

%files devel
%{_datadir}/aclocal/fontutil.m4
%{_libdir}/pkgconfig/fontutil.pc

%changelog
%autochangelog
