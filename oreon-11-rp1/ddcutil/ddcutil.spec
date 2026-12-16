# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d6b2a42378233aaff6188a0a5ff9fa0e959cb95742367e2cdfa2c6a023c7fe26

%bcond_with check
Name: ddcutil
Version: 3.0.2
Release: 1%{?dist}
Summary: Query and change monitor settings via DDC/CI
License: GPL-2.0-or-later
URL: https://www.ddcutil.com
Source0: https://github.com/rockowitz/ddcutil/archive/refs/tags/v%{version}.tar.gz
Patch0: no-werror.patch

BuildRequires: oreon-rpm-macros
BuildRequires: autoconf
BuildRequires: automake
BuildRequires: libtool
BuildRequires: make
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: kernel-headers
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(jansson)
BuildRequires: pkgconfig(libkmod)
BuildRequires: pkgconfig(libdrm)
BuildRequires: pkgconfig(libusb-1.0)
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xext)
BuildRequires: pkgconfig(xrandr)
BuildRequires: pkgconfig(udev)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(libacl)

%description
ddcutil queries and changes monitor settings over DDC/CI.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%prep
%oreon_sha256
%autosetup -n ddcutil-%{version} -p1

%build
autoreconf -fi
%configure --disable-static
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete -print

%check
%if %{with check}
make check
%endif

%ldconfig_scriptlets

%files
%license COPYING
%doc AUTHORS NEWS.md README.md
%{_bindir}/ddcutil
%{_libdir}/libddcutil.so.5*
%{_udevrulesdir}/60-ddcutil-i2c.rules
%{_udevrulesdir}/60-ddcutil-usb.rules
%{_mandir}/man1/ddcutil.1*
%{_datadir}/ddcutil/

%files devel
%{_includedir}/ddcutil_*.h
%{_libdir}/libddcutil.so
%{_libdir}/pkgconfig/ddcutil.pc
%{_mandir}/man3/*.3*

%changelog
%autochangelog
