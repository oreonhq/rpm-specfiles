# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6dab67eab50ec842ae55c797b180b853b8a8d3f0292cf4325a081fbb5b75ffc1
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-control-center
Version: 51.2.1
Release: 1%{?dist}
Summary: Utilities to configure the GNOME desktop
License: GPL-2.0-or-later AND CC0-1.0
URL: https://gitlab.gnome.org/GNOME/gnome-control-center
Source0: https://download.gnome.org/sources/gnome-control-center/51/gnome-control-center-%{version}.tar.xz

Requires: gnome-control-center-filesystem = %{version}-%{release}
Requires: libadwaita
Requires: gnome-settings-daemon
Requires: gnome-online-accounts
Requires: gsettings-desktop-schemas
Requires: gtk4
Requires: upower
Requires: accountsservice
Requires: alsa-lib
Requires: colord
Requires: cups-pk-helper
Requires: dbus
Requires: iso-codes
Requires: malcontent
Requires: tecla
Requires: gnome-bluetooth
Requires: bolt
Requires: NetworkManager-wifi
Requires: switcheroo-control

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: blueprint-compiler >= 0.19
BuildRequires: desktop-file-utils
BuildRequires: docbook-style-xsl
BuildRequires: libxslt
BuildRequires: gettext
BuildRequires: pkgconfig(accountsservice) >= 26.27.3
BuildRequires: pkgconfig(alsa)
BuildRequires: pkgconfig(cairo-gobject)
BuildRequires: pkgconfig(colord) >= 0.1.34
BuildRequires: pkgconfig(colord-gtk4) >= 0.1.24
BuildRequires: pkgconfig(cups)
BuildRequires: pkgconfig(epoxy)
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(gcr-4) >= 4.1.0
BuildRequires: pkgconfig(gdk-pixbuf-2.0) >= 2.23.0
BuildRequires: pkgconfig(gdk-wayland-3.0)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(glib-2.0) >= 2.76.6
BuildRequires: pkgconfig(gmodule-2.0)
BuildRequires: pkgconfig(gnome-bg-4)
BuildRequires: pkgconfig(gnome-desktop-4) >= 51
BuildRequires: pkgconfig(gnome-qr-gtk-4)
BuildRequires: pkgconfig(gnome-bluetooth-ui-3.0)
BuildRequires: pkgconfig(gnome-settings-daemon) >= 48
BuildRequires: pkgconfig(gnutls)
BuildRequires: pkgconfig(goa-1.0) >= 3.51.0
BuildRequires: pkgconfig(goa-backend-1.0) >= 3.51.0
BuildRequires: pkgconfig(gsettings-desktop-schemas) >= 51
BuildRequires: pkgconfig(gsound)
BuildRequires: pkgconfig(gtk4) >= 4.23.0
BuildRequires: pkgconfig(gtk4-wayland)
BuildRequires: pkgconfig(gtk4-x11)
BuildRequires: pkgconfig(gudev-1.0) >= 232
BuildRequires: pkgconfig(ibus-1.0) >= 1.5.2
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(krb5)
BuildRequires: pkgconfig(libadwaita-1) >= 1.8
BuildRequires: pkgconfig(libgtop-2.0)
BuildRequires: pkgconfig(libnm) >= 1.52.0
BuildRequires: pkgconfig(libnma-gtk4) >= 1.10.2
BuildRequires: pkgconfig(libpulse) >= 12.99.3
BuildRequires: pkgconfig(libpulse-mainloop-glib)
BuildRequires: pkgconfig(libsecret-1)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(libwacom) >= 1.4
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(malcontent-0) >= 0.14
BuildRequires: pkgconfig(mm-glib) >= 0.7
BuildRequires: pkgconfig(polkit-gobject-1) >= 0.103
BuildRequires: pkgconfig(pwquality) >= 1.2.2
BuildRequires: pkgconfig(smbclient)
BuildRequires: pkgconfig(tecla) >= 47.0
BuildRequires: pkgconfig(udisks2) >= 2.8.2
BuildRequires: pkgconfig(upower-glib) >= 1.90.6
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xi)
BuildRequires: wayland-devel
BuildRequires: setxkbmap
%endif

%description
GNOME Settings, also known as the GNOME Control Center, is the central place to configure the GNOME desktop: network and Bluetooth, displays, sound, input devices, online accounts, users, printers, power and appearance.

%package filesystem
Summary: GNOME Control Center directories
BuildArch: noarch

%description filesystem
The GNOME control-center provides a number of extension points for
applications. This package contains directories where applications can
install configuration files that are picked up by the control-center
utilities.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Ddocumentation=true -Dlocation-services=enabled -Dtests=false -Dmalcontent=true -Ddistributor_logo=%{_datadir}/pixmaps/fedora-logo.png -Ddark_mode_distributor_logo=%{_datadir}/pixmaps/system-logo-white.png
%oreon_meson_build

%install
%oreon_meson_install
mkdir -p %{buildroot}%{_datadir}/gnome/wm-properties
rm -rf %{buildroot}%{_datadir}/gnome/autostart
rm -rf %{buildroot}%{_datadir}/gnome/cursor-fonts
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc NEWS README.md

%files filesystem
%dir %{_datadir}/gnome-control-center
%dir %{_datadir}/gnome-control-center/keybindings
%dir %{_datadir}/gnome/wm-properties
