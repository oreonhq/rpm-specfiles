# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d4879ddb3d65ff1a8f19187497e6f13dc5d267bcac404a5d501218be355753d3

Name: xdg-desktop-portal
Version: 1.22.1
Release: 1%{?dist}
Summary: Desktop integration portal for sandboxed applications
License: LGPL-2.1-or-later
URL: https://github.com/flatpak/xdg-desktop-portal
Source0: https://github.com/flatpak/xdg-desktop-portal/releases/download/%{version}/xdg-desktop-portal-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: gettext
BuildRequires: python3
BuildRequires: python3-docutils
BuildRequires: python3-sphinx
BuildRequires: python-dbus
BuildRequires: python3-gobject
BuildRequires: python3-dbusmock
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(fuse3)
BuildRequires: pkgconfig(gdk-pixbuf-2.0)
BuildRequires: pkgconfig(libgeoclue-2.0)
BuildRequires: pkgconfig(libportal)
BuildRequires: pkgconfig(libpipewire-0.3)
BuildRequires: pkgconfig(gstreamer-plugins-base-1.0)
BuildRequires: pkgconfig(gstreamer-pbutils-1.0)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(gudev-1.0)
BuildRequires: pkgconfig(flatpak)
BuildRequires: pkgconfig(umockdev-1.0)
BuildRequires: bubblewrap
Requires: bubblewrap

%description
xdg-desktop-portal exposes desktop integration portals for sandboxed
applications through D-Bus.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%prep
%oreon_sha256
%autosetup -n xdg-desktop-portal-%{version} -p1

%build
%meson
%meson_build

%install
%meson_install
%find_lang xdg-desktop-portal --all-name

%check
%meson_test

%files -f xdg-desktop-portal.lang
%license COPYING
%doc NEWS README.md
%{_libexecdir}/xdg-desktop-portal
%{_libexecdir}/xdg-desktop-portal-*
%{_userunitdir}/xdg-desktop-portal.service
%{_userunitdir}/xdg-desktop-portal-rewrite-launchers.service
%{_datadir}/dbus-1/services/org.freedesktop.portal.Desktop.service
%{_datadir}/dbus-1/interfaces/org.freedesktop.portal.*.xml
%{_datadir}/xdg-desktop-portal/
%{_datadir}/applications/*.desktop
%{_mandir}/man5/portals.conf.5*
%{_mandir}/man5/xdg-desktop-portal*.5*

%files devel
%{_includedir}/xdg-desktop-portal/
%{_datadir}/pkgconfig/xdg-desktop-portal.pc

%changelog
%autochangelog
