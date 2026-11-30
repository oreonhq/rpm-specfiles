# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e98a211e51d8b9381d16b24a57cecb926a23e743b9e0b1ffc3e870206b7dee1a

Name: libXpresent
Version: 1.0.2
Release: 1%{?dist}
Summary: X Present extension library
License: MIT
URL: https://www.x.org
Source0: https://www.x.org/releases/individual/lib/libXpresent-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: make
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: xorg-x11-util-macros
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xext)
BuildRequires: pkgconfig(xfixes)
BuildRequires: pkgconfig(xrandr)
BuildRequires: pkgconfig(xproto)
BuildRequires: pkgconfig(presentproto)

%description
libXpresent is the X.Org client library for the Present extension.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: pkgconfig(x11)
Requires: pkgconfig(xext)
Requires: pkgconfig(xfixes)
Requires: pkgconfig(xrandr)
Requires: pkgconfig(presentproto)
%description devel
%{summary}.

%prep
%oreon_sha256
%autosetup -n libXpresent-%{version} -p1

%build
%configure --disable-static
%make_build

%install
%make_install INSTALL="install -p"
find %{buildroot} -name '*.la' -delete -print

%check
make check

%ldconfig_scriptlets

%files
%license COPYING
%{_libdir}/libXpresent.so.1*

%files devel
%{_includedir}/X11/extensions/Xpresent.h
%{_libdir}/libXpresent.so
%{_libdir}/pkgconfig/xpresent.pc
%{_mandir}/man3/*.3*

%changelog
%autochangelog
