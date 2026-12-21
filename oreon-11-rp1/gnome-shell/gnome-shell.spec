# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 70c9439d8f1956acafa92e301c3d95f4f113757db2c1273561d046d2eb5f5399
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-shell
Version: 51.2
Release: 1%{?dist}
Summary: Window management and application launching for GNOME
License: GPL-2.0-or-later
URL: https://wiki.gnome.org/Projects/GnomeShell
Source0: https://download.gnome.org/sources/gnome-shell/51/gnome-shell-%{version}.tar.xz

Requires: gdm
Requires: gcr
Requires: gjs
Requires: gtk4
Requires: libadwaita
Requires: libnma-gtk4
Requires: librsvg
Requires: mutter
Requires: upower
Requires: polkit
Requires: gsettings-desktop-schemas
Requires: gnome-settings-daemon
Requires: gnome-control-center
Requires: gnome-bluetooth
Requires: gstreamer1
Requires: gstreamer1-plugins-good
Requires: pipewire-gstreamer
Requires: xdg-user-dirs-gtk
Requires: at-spi2-atk
Requires: tecla
Requires: accountsservice
Requires: python3
Requires: switcheroo-control
Requires: geoclue
Requires: libgweather
Requires: gettext
Requires: xdg-desktop-portal-gtk
Requires: xdg-desktop-portal-gnome
Requires: webkitgtk6.0%{?_isa}
Requires: bolt
Requires: ibus

Provides: gnome-shell(api) = 51
Provides: desktop-notification-daemon = %{version}-%{release}
Provides: PolicyKit-authentication-agent = %{version}-%{release}
Provides: bundled(gvc)
Provides: bundled(libshew)

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gettext
BuildRequires: python3
BuildRequires: python3-docutils
BuildRequires: sassc
BuildRequires: gjs
BuildRequires: desktop-file-utils
BuildRequires: bash-completion
BuildRequires: mutter-devel >= 51.2
BuildRequires: pkgconfig(alsa)
BuildRequires: pkgconfig(atk-bridge-2.0)
BuildRequires: pkgconfig(bash-completion)
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(gcr-4)
BuildRequires: pkgconfig(gdk-pixbuf-2.0)
BuildRequires: pkgconfig(gio-2.0) >= 2.86.0
BuildRequires: pkgconfig(gio-unix-2.0)
BuildRequires: pkgconfig(girepository-2.0)
BuildRequires: pkgconfig(gjs-1.0) >= 1.87.1
BuildRequires: pkgconfig(glycin-2)
BuildRequires: pkgconfig(gnome-autoar-0)
BuildRequires: pkgconfig(gnome-bluetooth-3.0)
BuildRequires: pkgconfig(gnome-desktop-4)
BuildRequires: pkgconfig(gsettings-desktop-schemas) >= 50
BuildRequires: pkgconfig(gstreamer-base-1.0) >= 1.4.5
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(libecal-2.0)
BuildRequires: pkgconfig(libedataserver-1.2)
BuildRequires: pkgconfig(libnm)
BuildRequires: pkgconfig(libpipewire-0.3) >= 0.3.49
BuildRequires: pkgconfig(libpulse) >= 12.99.3
BuildRequires: pkgconfig(libpulse-mainloop-glib)
BuildRequires: pkgconfig(libsecret-1)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(librsvg-2.0)
BuildRequires: pkgconfig(pango)
BuildRequires: pkgconfig(polkit-agent-1) >= 0.100
BuildRequires: pkgconfig(systemd)
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xext)
BuildRequires: pkgconfig(xfixes)
BuildRequires: pkgconfig(egl)
BuildRequires: pkgconfig(gl)
%endif

%description
GNOME Shell provides core user interface functions for the GNOME desktop, like switching to windows and launching applications. It takes advantage of the capabilities of modern graphics hardware and introduces user interface concepts to provide a visually attractive and easy to use experience.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dtests=false -Dportal_helper=true
%oreon_meson_build

%install
%oreon_meson_install
mkdir -p %{buildroot}%{_datadir}/gnome-shell/extensions
mkdir -p %{buildroot}%{_datadir}/gnome-shell/search-providers
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc NEWS README.md
%dir %{_datadir}/gnome-shell/extensions
%dir %{_datadir}/gnome-shell/search-providers
