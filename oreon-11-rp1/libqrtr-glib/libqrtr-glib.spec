# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f22469fab6ae4256449ab13929566a8ecd555e15d06728682a8acf47f79460f5
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: libqrtr-glib
Version: 1.4.0
Release: 1%{?dist}
Summary: Support library to use and manage the QRTR (Qualcomm IPC Router) bus.
License: LGPL-2.1-or-later
URL: https://gitlab.freedesktop.org/mobile-broadband/libqrtr-glib
Source0:        https://gitlab.freedesktop.org/mobile-broadband/libqrtr-glib/-/archive/%{version}/%{name}-%{version}.tar.bz2

BuildRequires: oreon-rpm-macros
BuildRequires: meson >= 0.53
BuildRequires: clang
BuildRequires: glib2-devel >= 2.56
BuildRequires: gobject-introspection-devel
BuildRequires: gtk-doc
BuildRequires:  pkgconfig(gi-docgen)
BuildRequires: pkgconfig(gudev-1.0) >= 147
BuildRequires: python3

%description
This package contains the libraries that make it easier to use and
manage the QRTR (Qualcomm IPC Router) bus.

%package devel
Summary: Header files for adding QRTR support to applications that use glib
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: glib2-devel

%description devel
This package contains the header and pkg-config files for development
applications using QRTR functionality from applications that use glib.

%prep
%oreon_sha256
%autosetup -p1

%build
%meson -Dgtk_doc=true
%meson_build

%install
%meson_install
find %{buildroot}%{_datadir}/gtk-doc |xargs touch --reference meson.build
%oreon_autosplit opt:devel:%{_datadir}/gtk-doc/html/libqrtr-glib/

%check
%meson_test

%ldconfig_scriptlets

%oreon_files
%license LICENSES/LGPL-2.1-or-later.txt
%doc NEWS AUTHORS README.md

%oreon_files devel

%changelog
%autochangelog
