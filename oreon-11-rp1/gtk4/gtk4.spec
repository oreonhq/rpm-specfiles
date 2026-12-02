# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 05561abc25d1b1400136bf79ab68830cb4b053d1922ae97e551b3f19755bf3cb

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check

%bcond tracker %{?with_bootstrap:0}%{!?with_bootstrap:1}
%global _lto_cflags %{nil}

Name:           gtk4
Version:        4.24.2
Release:        1%{?dist}
Summary:        GTK 4 graphical user interface library
License:        LGPL-2.1-or-later AND LGPL-2.0-or-later AND Apache-2.0
URL:            https://gtk.org
Source0:        https://download.gnome.org/sources/gtk/4.24/gtk-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  glibc-devel
BuildRequires:  patchelf
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  perl
BuildRequires:  gi-docgen
BuildRequires:  python3
BuildRequires:  python3-docutils
BuildRequires:  sassc
BuildRequires:  desktop-file-utils
BuildRequires:  pkgconfig(shaderc)
BuildRequires:  /usr/bin/glslc
BuildRequires:  /usr/bin/g-ir-scanner
BuildRequires:  /usr/bin/glib-compile-resources
BuildRequires:  pkgconfig(glib-2.0) >= 2.89.3
BuildRequires:  pkgconfig(gio-2.0) >= 2.89.3
BuildRequires:  pkgconfig(gmodule-2.0) >= 2.89.3
BuildRequires:  pkgconfig(gobject-2.0) >= 2.89.3
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  pkgconfig(cairo) >= 1.18.2
BuildRequires:  pkgconfig(cairo-gobject) >= 1.18.2
BuildRequires:  pkgconfig(pango)
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(pangoft2)
BuildRequires:  pkgconfig(harfbuzz) >= 8.4.0
BuildRequires:  pkgconfig(harfbuzz-subset) >= 8.4.0
BuildRequires:  pkgconfig(fribidi) >= 1.0.6
BuildRequires:  pkgconfig(gdk-pixbuf-2.0) >= 2.30.0
BuildRequires:  pkgconfig(graphene-gobject-1.0) >= 1.10.0
BuildRequires:  pkgconfig(epoxy) >= 1.4
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(wayland-client) >= 1.24.0
BuildRequires:  pkgconfig(wayland-cursor)
BuildRequires:  pkgconfig(wayland-egl)
BuildRequires:  pkgconfig(wayland-protocols) >= 1.48
BuildRequires:  pkgconfig(xkbcommon) >= 0.2.0
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(xdamage)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xfixes)
BuildRequires:  pkgconfig(xi)
BuildRequires:  pkgconfig(xinerama)
BuildRequires:  pkgconfig(xrandr) >= 1.5
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcomposite)
BuildRequires:  pkgconfig(xrender)
BuildRequires:  cmake(VulkanHeaders)
BuildRequires:  pkgconfig(vulkan) >= 1.3
BuildRequires:  pkgconfig(cloudproviders)
BuildRequires:  pkgconfig(colord)
BuildRequires:  cups-devel
BuildRequires:  pkgconfig(sysprof-capture-4)
BuildRequires:  pkgconfig(libdrm)
%if %{with tracker}
BuildRequires:  pkgconfig(tinysparql-3.0)
%endif
BuildRequires:  pkgconfig(iso-codes)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(gstreamer-1.0)
BuildRequires:  pkgconfig(gstreamer-allocators-1.0) >= 1.28.0
BuildRequires:  pkgconfig(gstreamer-gl-1.0) >= 1.28.0
BuildRequires:  pkgconfig(gstreamer-play-1.0) >= 1.28.0
BuildRequires:  pkgconfig(gstreamer-player-1.0)
BuildRequires:  pkgconfig(gstreamer-audio-1.0)
BuildRequires:  pkgconfig(gstreamer-video-1.0)
BuildRequires:  pkgconfig(gstreamer-pbutils-1.0)
Requires:       adwaita-icon-theme
Requires:       hicolor-icon-theme
Requires:       gsettings-desktop-schemas
Requires:       shared-mime-info
Requires:       gtk-update-icon-cache

%description
GTK is a multi-platform toolkit for creating graphical user interfaces.
This package contains version 4 of GTK.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       cmake(VulkanHeaders)
Provides:       pkgconfig(gtk4) = %{version}

%description devel
Headers, pkg-config, and tools for developing applications with GTK 4.

%package demos
Summary:        Demonstration programs for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description demos
Demo and widget factory applications for GTK 4.

%prep
%oreon_sha256
%autosetup -n gtk-%{version} -p1

%build
%oreon_meson \
  -Dx11-backend=true \
  -Dwayland-backend=true \
  -Dbroadway-backend=true \
  -Dmedia-gstreamer=enabled \
  -Dprint-cups=enabled \
  -Dvulkan=enabled \
  -Dcloudproviders=enabled \
  -Dsysprof=enabled \
  %{?with_tracker:-Dtracker=enabled} \
  %{!?with_tracker:-Dtracker=disabled} \
  -Dcolord=enabled \
  -Df16c=enabled \
  -Dintrospection=enabled \
  -Ddocumentation=true \
  -Dman-pages=true \
  -Dbuild-demos=true \
  -Dbuild-testsuite=true \
  -Dbuild-examples=true \
  -Dbuild-tests=true
%oreon_meson_build

%install
%oreon_meson_install
rm -f %{buildroot}%{_libdir}/*.la
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
%find_lang gtk40
%find_lang gtk40-properties

%check
%if %{with check}
%oreon_meson_test
%endif

%ldconfig_scriptlets

%files -f gtk40.lang
%license COPYING
%doc README.md NEWS
%{_bindir}/gtk4-launch
%{_bindir}/gtk4-update-icon-cache
%{_bindir}/gtk4-broadwayd
%{_libdir}/libgtk-4.so.1*
%{_libdir}/gtk-4.0/
%{_libdir}/girepository-1.0/Gdk*.typelib
%{_libdir}/girepository-1.0/Gsk-4.0.typelib
%{_libdir}/girepository-1.0/Gtk-4.0.typelib
%{_datadir}/glib-2.0/schemas/org.gtk.gtk4.Settings.*.xml
%{_datadir}/gtk-4.0/
%{_datadir}/icons/hicolor/*/emotes/*
%{_mandir}/man1/gtk4-launch.1*
%{_mandir}/man1/gtk4-update-icon-cache.1*
%{_mandir}/man1/gtk4-broadwayd.1*

%files devel -f gtk40-properties.lang
%{_bindir}/gtk4-builder-tool
%{_bindir}/gtk4-image-tool
%{_bindir}/gtk4-path-tool
%{_bindir}/gtk4-query-settings
%{_bindir}/gtk4-rendernode-tool
%{_includedir}/gtk-4.0/
%{_libdir}/libgtk-4.so
%{_libdir}/pkgconfig/gtk4*.pc
%{_datadir}/gir-1.0/*.gir
%{_datadir}/gettext/
%{_datadir}/doc/gtk4/
%{_datadir}/bash-completion/completions/gtk4-builder-tool
%{_datadir}/bash-completion/completions/gtk4-image-tool
%{_datadir}/bash-completion/completions/gtk4-path-tool
%{_datadir}/bash-completion/completions/gtk4-rendernode-tool
%{_mandir}/man1/gtk4-builder-tool.1*
%{_mandir}/man1/gtk4-image-tool.1*
%{_mandir}/man1/gtk4-path-tool.1*
%{_mandir}/man1/gtk4-query-settings.1*
%{_mandir}/man1/gtk4-rendernode-tool.1*

%files demos
%{_bindir}/gtk4-demo
%{_bindir}/gtk4-demo-application
%{_bindir}/gtk4-node-editor
%{_bindir}/gtk4-print-editor
%{_bindir}/gtk4-widget-factory
%{_datadir}/applications/org.gtk.Demo4.desktop
%{_datadir}/applications/org.gtk.PrintEditor4.desktop
%{_datadir}/applications/org.gtk.WidgetFactory4.desktop
%{_datadir}/applications/org.gtk.gtk4.NodeEditor.desktop
%{_datadir}/metainfo/
%{_datadir}/glib-2.0/schemas/org.gtk.Demo4.gschema.xml
%{_datadir}/icons/hicolor/*/apps/org.gtk.*
%{_datadir}/bash-completion/completions/gtk4-demo
%{_datadir}/bash-completion/completions/gtk4-node-editor
%{_datadir}/bash-completion/completions/gtk4-print-editor
%{_datadir}/bash-completion/completions/gtk4-widget-factory
%{_mandir}/man1/gtk4-demo.1*
%{_mandir}/man1/gtk4-demo-application.1*
%{_mandir}/man1/gtk4-node-editor.1*
%{_mandir}/man1/gtk4-print-editor.1*
%{_mandir}/man1/gtk4-widget-factory.1*

%changelog
%autochangelog
