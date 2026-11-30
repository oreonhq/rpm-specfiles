# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d4d65933b704d4c8d4ca9747dc511b883e35099abe534c8560f2aab3017e4cd4

Name: geoclue
Version: 2.8.2
Release: 1%{?dist}
Summary: Geolocation service
License: GPL-2.0-or-later
URL: https://gitlab.freedesktop.org/geoclue/geoclue
Source0: https://gitlab.freedesktop.org/geoclue/geoclue/-/archive/%{version}/geoclue-%{version}.tar.bz2

BuildRequires: oreon-rpm-macros
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: gettext
BuildRequires: gtk-doc
BuildRequires: gobject-introspection
BuildRequires: vala
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(libnotify)
BuildRequires: pkgconfig(avahi-client)
BuildRequires: pkgconfig(avahi-glib)
BuildRequires: pkgconfig(mm-glib)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(udev)
%{?sysusers_requires_compat}

%description
GeoClue provides location information to applications over D-Bus.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%prep
%oreon_sha256
%autosetup -n geoclue-%{version} -p1

%build
%meson -Ddbus-srv-user=geoclue
%meson_build

%install
%meson_install
install -dpm0755 %{buildroot}%{_sharedstatedir}/geoclue
%find_lang geoclue

%pre
%sysusers_create_compat %{buildroot}%{_sysusersdir}/geoclue-sysusers.conf

%ldconfig_scriptlets
%systemd_post geoclue.service

%preun
%systemd_preun geoclue.service

%postun
%systemd_postun_with_restart geoclue.service

%files -f geoclue.lang
%license COPYING COPYING.LIB
%doc NEWS README.md
%{_libexecdir}/geoclue
%{_libexecdir}/geoclue-2.0/
%{_libdir}/libgeoclue-2.so.0*
%{_unitdir}/geoclue.service
%{_sysusersdir}/geoclue-sysusers.conf
%dir %attr(0755,geoclue,geoclue) %{_sharedstatedir}/geoclue
%{_sysconfdir}/geoclue/
%{_datadir}/dbus-1/system-services/org.freedesktop.GeoClue2.service
%{_datadir}/dbus-1/system.d/org.freedesktop.GeoClue2.conf
%{_datadir}/dbus-1/system.d/org.freedesktop.GeoClue2.Agent.conf
%{_datadir}/dbus-1/services/org.freedesktop.GeoClue2.Agent.service
%{_datadir}/applications/geoclue-demo-agent.desktop
%{_datadir}/polkit-1/rules.d/*
%{_libdir}/girepository-1.0/Geoclue-2.0.typelib
%{_mandir}/man5/geoclue.5*

%files devel
%{_includedir}/libgeoclue-2.0/
%{_libdir}/libgeoclue-2.so
%{_libdir}/pkgconfig/libgeoclue-2.0.pc
%{_datadir}/gir-1.0/Geoclue-2.0.gir
%{_datadir}/vala/vapi/libgeoclue-2.0.vapi
%{_datadir}/vala/vapi/libgeoclue-2.0.deps
%{_datadir}/gtk-doc/html/libgeoclue/

%changelog
%autochangelog
