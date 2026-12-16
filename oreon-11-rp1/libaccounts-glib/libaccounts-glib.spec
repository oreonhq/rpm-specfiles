# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a8407a5897a2e425ea1aa955ecf88485dd2fd417919de275b27c781a5d0637a5

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libaccounts-glib
Version:        1.27
Release:        1%{?dist}
Summary:        GLib library for managing the accounts database
License:        LGPL-2.1-only
URL:            https://gitlab.com/accounts-sso/libaccounts-glib
Source0:        https://gitlab.com/accounts-sso/libaccounts-glib/-/archive/VERSION_%{version}/libaccounts-glib-VERSION_%{version}.tar.gz
Patch0:         libaccounts-glib-no-docs.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  pkgconf
BuildRequires:  gobject-introspection-devel
BuildRequires:  vala
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(check)
BuildRequires: /usr/bin/dbus-run-session

%description
A low-level GLib library for managing account settings used by Accounts-SSO.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(libaccounts-glib) = %{version}

%description devel
Headers, typelibs, and the pkg-config file for libaccounts-glib.

%prep
%oreon_sha256
%autosetup -n libaccounts-glib-VERSION_%{version} -p1

%build
%meson
%meson_build

%install
%meson_install

%check
dbus-run-session -- %{__meson} test -C %{_vpath_builddir} --num-processes %{_smp_build_ncpus} --print-errorlogs

%ldconfig_scriptlets

%files
%license COPYING
%doc README.md
%{_bindir}/ag-backup
%{_bindir}/ag-tool
%{_libdir}/libaccounts-glib.so.0*
%{_libdir}/girepository-1.0/
%{_datadir}/xml/accounts/
%{_datadir}/dbus-1/

%files devel
%{_includedir}/libaccounts-glib/
%{_libdir}/libaccounts-glib.so
%{_libdir}/pkgconfig/libaccounts-glib.pc
%{_datadir}/gir-1.0/
%{_datadir}/vala/vapi/
%{_datadir}/gettext/its/

%changelog
%autochangelog
