# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a4fe45deae5d751a3587a81deebe59e17962286f71af41675894fa2ab96f59f4

%bcond_with check
Name: ibus
Version: 1.5.35
Release: 1%{?dist}
Summary: Intelligent Input Bus for Linux and Unix
License: LGPL-2.1-or-later
URL: https://github.com/ibus/ibus
Source0: https://github.com/ibus/ibus/releases/download/%{version}/ibus-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: make
BuildRequires: gcc
BuildRequires: pkgconfig
BuildRequires: gettext
BuildRequires: gtk-doc
BuildRequires: gobject-introspection
BuildRequires: vala
BuildRequires: python3
BuildRequires: python3-gobject
BuildRequires: unicode-emoji
BuildRequires: unicode-ucd
BuildRequires: unicode-cldr-common
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(gobject-2.0)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gtk+-2.0)
BuildRequires: pkgconfig(gtk+-3.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(iso-codes)
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(libnotify)
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: pkgconfig(x11)
BuildRequires: pkgconfig(xtst)
BuildRequires: pkgconfig(xfixes)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(dconf)
BuildRequires: pkgconfig(dbusmenu-glib-0.4)
BuildRequires: pkgconfig(dbusmenu-gtk3-0.4)
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(wayland-protocols)

%description
IBus is an input method framework with support for GTK and Wayland.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%package gtk2
Summary: GTK 2 input method module for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description gtk2
%{summary}.

%package gtk3
Summary: GTK 3 input method module for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description gtk3
%{summary}.

%package gtk4
Summary: GTK 4 input method module for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description gtk4
%{summary}.

%prep
%oreon_sha256
%autosetup -n ibus-%{version} -p1

%build
%configure \
  --disable-static \
  --enable-gtk2 \
  --enable-gtk3 \
  --enable-gtk4 \
  --enable-wayland \
  --enable-xim \
  --enable-appindicator \
  --enable-systemd-services \
  --enable-gtk-doc \
  --enable-emoji-dict \
  --enable-unicode-dict \
  --with-unicode-emoji-dir=%{_datadir}/unicode/emoji \
  --with-emoji-annotation-dir=%{_datadir}/unicode/cldr/common/annotations \
  --with-ucd-dir=%{_datadir}/unicode/ucd
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete -print
%find_lang ibus --all-name

%check
%if %{with check}
make check
%endif

%ldconfig_scriptlets

%files -f ibus.lang
%license COPYING COPYING.unicode
%doc AUTHORS NEWS README
%{_bindir}/ibus
%{_bindir}/ibus-daemon
%{_bindir}/ibus-setup
%{_bindir}/ibus-engine
%{_libexecdir}/ibus-*
%{_libdir}/libibus-1.0.so.5*
%{_libdir}/girepository-1.0/IBus-1.0.typelib
%{_userunitdir}/*
%{_datadir}/ibus/
%{_datadir}/applications/*.desktop
%{_datadir}/glib-2.0/schemas/*
%{_datadir}/dbus-1/services/*
%{_datadir}/icons/hicolor/*/apps/ibus*
%{_datadir}/metainfo/*
%{_datadir}/bash-completion/completions/ibus
%{_mandir}/man1/ibus.1*
%{_mandir}/man1/ibus-daemon.1*
%{_mandir}/man1/ibus-setup.1*
%{_mandir}/man5/ibus.5*
%{python3_sitelib}/gi/overrides/IBus.py*

%files gtk2
%{_libdir}/gtk-2.0/*/immodules/im-ibus.so

%files gtk3
%{_libdir}/gtk-3.0/*/immodules/im-ibus.so

%files gtk4
%{_libdir}/gtk-4.0/*/immodules/libim-ibus.so

%files devel
%{_includedir}/ibus-1.0/
%{_libdir}/libibus-1.0.so
%{_libdir}/pkgconfig/ibus-1.0.pc
%{_datadir}/gir-1.0/IBus-1.0.gir
%{_datadir}/vala/vapi/ibus-1.0.vapi
%{_datadir}/vala/vapi/ibus-1.0.deps
%{_datadir}/gtk-doc/html/ibus/

%changelog
%autochangelog
