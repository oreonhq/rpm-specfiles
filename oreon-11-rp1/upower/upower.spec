# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d900f175e39fbc0dfd8632f7c70606e10f79903ee4171d199aa777dfa3a396e2

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: upower
Version: 1.91.5
Release: 1%{?dist}
Summary: Power management service
License: GPL-2.0-or-later
URL: https://upower.freedesktop.org
Source0: https://gitlab.freedesktop.org/upower/upower/-/archive/v%{version}/upower-v%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: pkgconfig
BuildRequires: gtk-doc
BuildRequires: gobject-introspection
BuildRequires: docbook-style-xsl
BuildRequires: gettext
BuildRequires: pkgconfig(glib-2.0) >= 2.76
BuildRequires: pkgconfig(gobject-2.0) >= 2.76
BuildRequires: pkgconfig(gio-2.0) >= 2.76
BuildRequires: pkgconfig(gio-unix-2.0) >= 2.76
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gudev-1.0) >= 238
BuildRequires: pkgconfig(libimobiledevice-1.0)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(systemd)
BuildRequires: pkgconfig(udev)
BuildRequires: pkgconfig(polkit-gobject-1) >= 0.103
BuildRequires: pkgconfig(umockdev-1.0)
BuildRequires: /usr/bin/xsltproc
BuildRequires: python3
BuildRequires: python-dbus
BuildRequires: python3-gobject
BuildRequires: python3-dbusmock
BuildRequires: dbus-daemon
BuildRequires: python3-packaging
BuildRequires: umockdev
Requires: systemd

%description
UPower is a D-Bus service that enumerates power sources such as batteries
and AC adapters, and reports their state to desktop environments.

%package devel
Summary: Development files for upower
Requires: upower%{?_isa} = %{version}-%{release}

%description devel
Headers, pkg-config file and GObject introspection data for libupower-glib.

%package devel-docs
Summary: API documentation for %{name}
BuildArch: noarch

%description devel-docs
API documentation for upower.

%prep
%oreon_sha256
%autosetup -n upower-v%{version} -p1

%build
%oreon_meson
%oreon_meson_build

%install
%oreon_meson_install
rm -rf %{buildroot}%{_libexecdir}/upower/integration-test.py %{buildroot}%{_libexecdir}/upower/output_checker.py %{buildroot}%{_libexecdir}/upower/tests %{buildroot}%{_datadir}/installed-tests
%oreon_autosplit 'skip:%{_sysconfdir}/UPower/UPower.conf' 'devel-docs:%{_datadir}/gtk-doc'

%check
%oreon_meson_test

%post
%systemd_post upower.service

%preun
%systemd_preun upower.service

%postun
%systemd_postun_with_restart upower.service

%oreon_files
%license COPYING
%doc NEWS README.md
%dir %{_sysconfdir}/UPower
%config(noreplace) %{_sysconfdir}/UPower/UPower.conf
%dir %{_localstatedir}/lib/upower

%oreon_files devel

%oreon_files devel-docs

%changelog
%autochangelog
