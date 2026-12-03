# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2facfb530ddcd20c03ed4758ef934e832626c393e2cacd23fc1249b7ed0e4246

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global debug_package %{nil}

Name:           gtk-doc
Version:        1.37.0
Release:        1%{?dist}
%global major_minor 1.36
Summary:        API documentation generation tool for GTK+ and GNOME
License:        GPL-2.0-or-later AND GFDL-1.1-no-invariants-or-later
URL:            https://gitlab.gnome.org/GNOME/gtk-doc/
Source0:        http://download.gnome.org/sources/%{name}/%{major_minor}/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  /usr/bin/xsltproc
BuildRequires:  python3-parameterized
BuildRequires:  docbook-style-xsl >= 1.79.2-2
BuildRequires:  docbook-utils
BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  glib2-devel
BuildRequires:  pkgconfig(sysprof-capture-4) >= 3.38.0
BuildRequires:  meson
BuildRequires:  python3-devel
BuildRequires:  python3-lxml
BuildRequires:  python3-pygments
BuildRequires:  yelp-tools

Requires:       /usr/bin/xsltproc
Requires:       cmake-filesystem
Requires:       docbook-style-xsl
Requires:       docbook-utils
Requires:       python3-lxml
Requires:       python3-pygments
Provides:       pkgconfig(gtk-doc) = %{version}

%description
gtk-doc is a tool for generating API reference documentation.
It is used for generating the documentation for GTK+, GLib
and GNOME.

%prep
%oreon_sha256
%autosetup -p1
mv doc/README doc/README.docs

%build
%meson -Dtests=true
%meson_build

%install
%meson_install
%py_byte_compile %{__python3} %{buildroot}%{_datadir}/gtk-doc/

%check
%meson_test

%files
%license COPYING COPYING-DOCS
%doc README.md doc/* examples
%{_bindir}/*
%{_datadir}/aclocal/gtk-doc.m4
%{_datadir}/gtk-doc/
%{_datadir}/pkgconfig/gtk-doc.pc
%{_datadir}/help/*/gtk-doc-manual/
%{_libdir}/cmake/GtkDoc/

%changelog
%autochangelog
