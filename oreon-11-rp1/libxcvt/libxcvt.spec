# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a929998a8767de7dfa36d6da4751cdbeef34ed630714f2f4a767b351f2442e01

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libxcvt
Version:        0.1.3
Release:        1%{?dist}
Summary:        VESA CVT standard timing modeline library
License:        MIT
URL:            https://gitlab.freedesktop.org/xorg/lib/libxcvt
Source0:        https://www.x.org/releases/individual/lib/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  meson
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  pkgconf

%description
libxcvt is a library providing a standalone version of the X server
implementation of the VESA CVT standard timing modelines. It also
ships the cvt command-line tool.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(libxcvt) = %{version}

%description devel
Headers and the pkg-config file for libxcvt.

%prep
%oreon_sha256
%autosetup -p1

%build
%meson
%meson_build

%install
%meson_install

%ldconfig_scriptlets

%files
%license COPYING
%doc README.md
%{_bindir}/cvt
%{_libdir}/libxcvt.so.0*
%{_mandir}/man1/cvt.1*

%files devel
%{_includedir}/libxcvt/
%{_libdir}/libxcvt.so
%{_libdir}/pkgconfig/libxcvt.pc

%changelog
%autochangelog
