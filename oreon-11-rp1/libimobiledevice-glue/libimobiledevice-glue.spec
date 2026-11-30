# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 920ce01382a32695f49b23292b4979a03f0afd16c58e8755d8b7f41804acc1a9

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libimobiledevice-glue
Version:        1.3.3
Release:        1%{?dist}
Summary:        Common code library for the libimobiledevice project
License:        LGPL-2.1-or-later
URL:            https://libimobiledevice.org
Source0:        https://github.com/libimobiledevice/libimobiledevice-glue/releases/download/%{version}/libimobiledevice-glue-%{version}.tar.bz2

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(libplist-2.0)
BuildRequires:  make

%description
A library with common code used by the libraries and tools around the
libimobiledevice project.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(libimobiledevice-glue-1.0) = %{version}

%description devel
Headers and the pkg-config file for libimobiledevice-glue.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure --disable-static
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete

%ldconfig_scriptlets

%files
%license COPYING
%doc README.md
%{_libdir}/libimobiledevice-glue-1.0.so.0*

%files devel
%{_includedir}/libimobiledevice-glue/
%{_libdir}/libimobiledevice-glue-1.0.so
%{_libdir}/pkgconfig/libimobiledevice-glue-1.0.pc

%changelog
%autochangelog
