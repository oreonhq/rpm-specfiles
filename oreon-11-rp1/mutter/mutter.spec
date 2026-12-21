# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6dbdcb65e7ee8b7821ca97875347d804ba9207720169eba307a321f025181b3d
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: mutter
Version: 51.2
Release: 1%{?dist}
Summary: Window and compositing manager based on Clutter
License: GPL-2.0-or-later
URL: https://gitlab.gnome.org/GNOME/mutter
Source0: https://download.gnome.org/sources/mutter/51/mutter-%{version}.tar.xz

Requires: gnome-settings-daemon
Requires: gnome-control-center-filesystem
Requires: gsettings-desktop-schemas
Requires: dbus
Requires: python3-argcomplete
Requires: xwayland
Requires: libwacom-data
Requires: pipewire

Provides: bundled(gvdb)

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gettext
BuildRequires: python3-docutils
BuildRequires: python3-argcomplete
BuildRequires: bash-completion
BuildRequires: libxcvt
BuildRequires: xwayland
BuildRequires: xkeyboard-config
BuildRequires: pkgconfig(atk) >= 2.5.3
BuildRequires: pkgconfig(bash-completion)
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(colord) >= 1.4.5
BuildRequires: pkgconfig(egl)
BuildRequires: pkgconfig(fribidi) >= 1.0.0
BuildRequires: pkgconfig(gbm) >= 17.3
BuildRequires: pkgconfig(gio-unix-2.0) >= 2.81.1
BuildRequires: pkgconfig(gl)
BuildRequires: pkgconfig(glesv2)
BuildRequires: pkgconfig(glib-2.0) >= 2.81.1
BuildRequires: pkgconfig(gmodule-no-export-2.0)
BuildRequires: pkgconfig(gnome-desktop-4)
BuildRequires: pkgconfig(gobject-introspection-1.0) >= 1.41.4
BuildRequires: pkgconfig(graphene-gobject-1.0)
BuildRequires: pkgconfig(gsettings-desktop-schemas) >= 47
BuildRequires: pkgconfig(gtk4) >= 4.14.0
BuildRequires: pkgconfig(gudev-1.0) >= 232
BuildRequires: pkgconfig(harfbuzz)
BuildRequires: pkgconfig(lcms2) >= 2.6
BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(libcanberra)
BuildRequires: pkgconfig(libdisplay-info)
BuildRequires: pkgconfig(libdrm) >= 2.4.118
BuildRequires: pkgconfig(libei-1.0) >= 1.3.901
BuildRequires: pkgconfig(libeis-1.0) >= 1.3.901
BuildRequires: pkgconfig(libevdev)
BuildRequires: pkgconfig(libinput) >= 1.31.0
BuildRequires: pkgconfig(libpipewire-0.3) >= 1.6.0
BuildRequires: pkgconfig(libstartup-notification-1.0)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(libwacom)
BuildRequires: pkgconfig(pango)
BuildRequires: pkgconfig(pangocairo)
BuildRequires: pkgconfig(pixman-1) >= 0.42
BuildRequires: pkgconfig(sm)
BuildRequires: pkgconfig(sysprof-capture-4)
BuildRequires: pkgconfig(udev)
BuildRequires: pkgconfig(libudev)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-cursor)
BuildRequires: pkgconfig(wayland-egl)
BuildRequires: pkgconfig(wayland-protocols) >= 1.48
BuildRequires: pkgconfig(wayland-server) >= 1.24
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(x11-xcb)
BuildRequires: pkgconfig(xau)
BuildRequires: pkgconfig(xcb-res)
BuildRequires: pkgconfig(xcomposite)
BuildRequires: pkgconfig(xcursor)
BuildRequires: pkgconfig(xdamage)
BuildRequires: pkgconfig(xext)
BuildRequires: pkgconfig(xfixes)
BuildRequires: pkgconfig(xi)
BuildRequires: pkgconfig(xinerama)
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: pkgconfig(xkbregistry)
BuildRequires: pkgconfig(xrandr)
BuildRequires: pkgconfig(xwayland)
%endif

%description
Mutter is a Wayland display server and X11 window manager and compositor library. It is the window manager and compositor of the GNOME desktop.

%package devel
Summary: Development files for mutter
Requires: mutter%{?_isa} = %{version}-%{release}

%description devel
The mutter-devel package contains libraries and header files for
developing applications that use mutter.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dtests=disabled -Dinstalled_tests=false
%oreon_meson_build

%install
%oreon_meson_install
rm -f %{buildroot}%{_libdir}/*.la
%oreon_filelist_devel

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc NEWS

%files devel -f %{_builddir}/%{name}-devel.files
