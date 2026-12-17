# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6ed3e976133962c1c88f6c66928ba0d0a17a570843577d31e783dc891659e5d8

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libaccounts-qt
Version:        1.17
Release:        1%{?dist}
Summary:        Qt library for managing the accounts database
License:        LGPL-2.1-only
URL:            https://gitlab.com/accounts-sso/libaccounts-qt
Source0:        https://gitlab.com/accounts-sso/libaccounts-qt/-/archive/VERSION_%{version}/libaccounts-qt-VERSION_%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  qt6-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  doxygen
BuildRequires:  graphviz
BuildRequires:  dbus
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  libaccounts-glib-devel
BuildRequires:  make
BuildRequires: dbus-daemon

%description
Qt bindings for the accounts database used by Accounts-SSO.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(accounts-qt6) = %{version}
Provides:       cmake(AccountsQt6) = %{version}

%description devel
Headers and development files for libaccounts-qt.

%prep
%oreon_sha256
%autosetup -n libaccounts-qt-VERSION_%{version} -p1

%build
export PATH="%{_qt6_libexecdir}:%{_qt6_bindir}:$PATH"
%qmake_qt6 PREFIX=%{_prefix} LIBDIR=%{_libdir}
%make_build

%install
export PATH="%{_qt6_libexecdir}:%{_qt6_bindir}:$PATH"
%make_install INSTALL_ROOT=%{buildroot}
rm -f %{buildroot}%{_bindir}/accountstest

%check
export QT_QPA_PLATFORM=offscreen
dbus-run-session -- %make_build check

%ldconfig_scriptlets

%files
%license COPYING
%doc README.md
%{_libdir}/libaccounts-qt6.so.*
%{_docdir}/accounts-qt/

%files devel
%{_includedir}/accounts-qt6/
%{_libdir}/libaccounts-qt6.so
%{_libdir}/pkgconfig/accounts-qt6.pc
%{_libdir}/cmake/AccountsQt6/

%changelog
%autochangelog
