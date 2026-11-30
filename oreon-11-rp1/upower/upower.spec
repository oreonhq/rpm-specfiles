# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d900f175e39fbc0dfd8632f7c70606e10f79903ee4171d199aa777dfa3a396e2

Name: upower
Version: 1.91.5
Release: 1%{?dist}
Summary: Power management service
License: GPL-2.0-or-later
URL: https://gitlab.freedesktop.org/upower/upower
Source0: https://gitlab.freedesktop.org/upower/upower/-/archive/v%{version}/upower-v%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: gtk-doc
BuildRequires: gobject-introspection
BuildRequires: gettext
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gobject-2.0)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(libgudev-1.0)
BuildRequires: pkgconfig(libimobiledevice-1.0)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(polkit-gobject-1)
BuildRequires: pkgconfig(umockdev-1.0)
BuildRequires: python3
BuildRequires: python-dbus
BuildRequires: python3-gobject
BuildRequires: python3-dbusmock
Requires: systemd

%description
UPower enumerates power sources and notifies applications of power events.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%package devel-docs
Summary: API documentation for %{name}
BuildArch: noarch
%description devel-docs
%{summary}.

%prep
%oreon_sha256
%autosetup -n upower-v%{version} -p1

%build
%meson
%meson_build

%install
%meson_install
%find_lang upower

%check
%meson_test

%ldconfig_scriptlets
%systemd_post upower.service

%preun
%systemd_preun upower.service

%postun
%systemd_postun_with_restart upower.service

%files -f upower.lang
%license COPYING
%doc NEWS README.md
%{_bindir}/upower
%{_libexecdir}/upowerd
%{_libdir}/libupower-glib.so.3*
%{_unitdir}/upower.service
%{_udevrulesdir}/*.rules
%{_udevhwdbdir}/*.hwdb
%{_datadir}/dbus-1/system-services/org.freedesktop.UPower.service
%{_datadir}/dbus-1/system.d/org.freedesktop.UPower.conf
%{_datadir}/polkit-1/actions/org.freedesktop.upower.policy
%{_datadir}/zsh/site-functions/_upower
%{_mandir}/man1/upower.1*
%{_mandir}/man8/upowerd.8*
%{_mandir}/man8/UPower.8*
%{_sysconfdir}/UPower/
%{_libdir}/girepository-1.0/UPowerGlib-1.0.typelib

%files devel
%{_includedir}/libupower-glib/
%{_libdir}/libupower-glib.so
%{_libdir}/pkgconfig/upower-glib.pc
%{_datadir}/gir-1.0/UPowerGlib-1.0.gir

%files devel-docs
%{_datadir}/gtk-doc/html/UPower/

%changelog
%autochangelog
