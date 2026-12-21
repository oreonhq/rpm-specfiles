# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4bf45440ce7a899f2eca4d20343d31fc620fa2a3fe53bb929de244305330e930
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: localsearch
Version: 3.12.0
Release: 1%{?dist}
Summary: Localsearch and metadata extractors
License: GPL-2.0-or-later AND LGPL-2.1-or-later
URL: https://gnome.pages.gitlab.gnome.org/localsearch/
Source0: https://download.gnome.org/sources/localsearch/3.12/localsearch-%{version}.tar.xz

%global __provides_exclude_from ^%{_libdir}/localsearch-3.0/
%global __requires_exclude ^(libtracker-extract\.so|libtracker-extract-zip\.so|libextract-.*\.so|libwriteback-.*\.so)

Provides: tracker-miners = %{version}-%{release}
Provides: tracker-miners%{?_isa} = %{version}-%{release}

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: asciidoc
BuildRequires: gcc-c++
BuildRequires: giflib-devel
BuildRequires: systemd-rpm-macros
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(enca)
BuildRequires: pkgconfig(exempi-2.0)
BuildRequires: pkgconfig(flac)
BuildRequires: pkgconfig(gexiv2-0.16)
BuildRequires: pkgconfig(gobject-introspection-1.0)
BuildRequires: pkgconfig(gstreamer-1.0)
BuildRequires: pkgconfig(gstreamer-pbutils-1.0)
BuildRequires: pkgconfig(gstreamer-tag-1.0)
BuildRequires: pkgconfig(icu-i18n)
BuildRequires: pkgconfig(icu-uc)
BuildRequires: pkgconfig(libavformat)
BuildRequires: pkgconfig(libcue)
BuildRequires: pkgconfig(libexif)
BuildRequires: pkgconfig(libgsf-1)
BuildRequires: pkgconfig(libgxps)
BuildRequires: pkgconfig(libjpeg)
BuildRequires: pkgconfig(libmediainfo)
BuildRequires: pkgconfig(libpng)
BuildRequires: pkgconfig(libseccomp)
BuildRequires: pkgconfig(libtiff-4)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(libzip)
BuildRequires: pkgconfig(poppler-glib)
BuildRequires: pkgconfig(totem-plparser)
BuildRequires: pkgconfig(tinysparql-3.0) >= 3.11
BuildRequires: pkgconfig(vorbisfile)
BuildRequires: pkgconfig(libosinfo-1.0)
BuildRequires: pkgconfig(libnm)
BuildRequires: pkgconfig(upower-glib)
%endif

%description
Tinysparql is a powerful desktop-neutral first class object database,
tag/metadata database and search tool.

This package contains various miners and metadata extractors for tinysparql.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dsystemd_user_services_dir=%{_userunitdir} -Dcue=enabled -Dlibav=enabled -Dlibmediainfo=enabled -Dplaylist=enabled -Diso=enabled
%oreon_meson_build

%install
%oreon_meson_install
%find_lang localsearch3

%post
%systemd_user_post localsearch-3.service localsearch-control-3.service localsearch-writeback-3.service

%preun
%systemd_user_preun localsearch-3.service localsearch-control-3.service localsearch-writeback-3.service

%postun
%systemd_user_postun_with_restart localsearch-3.service localsearch-control-3.service localsearch-writeback-3.service

%files -f localsearch3.lang
%license COPYING*
%doc AUTHORS NEWS README.md
%config(noreplace) %{_sysconfdir}/xdg/autostart/localsearch-3.desktop
%{_bindir}/localsearch
%{_libdir}/localsearch-3.0/
%{_libexecdir}/localsearch-3
%{_libexecdir}/localsearch-control-3
%{_libexecdir}/localsearch-extractor-3
%{_libexecdir}/localsearch-endpoint-3
%{_libexecdir}/localsearch-writeback-3
%{_datadir}/bash-completion/completions/localsearch
%{_datadir}/dbus-1/interfaces/org.freedesktop.Tracker3.Miner.Files.Index.xml
%{_datadir}/dbus-1/interfaces/org.freedesktop.Tracker3.Miner.xml
%{_datadir}/dbus-1/services/org.freedesktop.LocalSearch3.*
%{_datadir}/dbus-1/services/org.freedesktop.Tracker3.*
%{_datadir}/glib-2.0/schemas/*
%{_datadir}/localsearch3/
%{_mandir}/man1/localsearch*.1*
%{_userunitdir}/localsearch*.service
