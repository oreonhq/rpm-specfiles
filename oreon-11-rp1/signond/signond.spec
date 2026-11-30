# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3dd57c25e1bf1583b2cb857f96831e38e73d40264ff66ca43e63bb7233f76828

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           signond
Version:        8.61
Release:        1%{?dist}
Summary:        D-Bus service for user authentication
License:        LGPL-2.1-only
URL:            https://gitlab.com/accounts-sso/signond
Source0:        https://gitlab.com/accounts-sso/signond/-/archive/VERSION_%{version}/signond-VERSION_%{version}.tar.gz
Patch0:         qt6.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  qt6-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  doxygen
BuildRequires:  graphviz
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  make

%description
A D-Bus service that performs user authentication on behalf of client applications.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(libsignon-qt6) = %{version}
Provides:       pkgconfig(signond) = %{version}
Provides:       pkgconfig(signon-plugins) = %{version}
Provides:       pkgconfig(signon-plugins-common) = %{version}
Provides:       pkgconfig(SignOnExtension) = %{version}
Provides:       cmake(SignOnQt6) = %{version}

%description devel
Headers and development files for signond.

%prep
%oreon_sha256
%autosetup -n signond-VERSION_%{version} -p1

%build
export PATH="%{_qt6_libexecdir}:%{_qt6_bindir}:$PATH"
%qmake_qt6 PREFIX=%{_prefix} LIBDIR=%{_libdir}
%make_build

%install
export PATH="%{_qt6_libexecdir}:%{_qt6_bindir}:$PATH"
%make_install INSTALL_ROOT=%{buildroot}

%ldconfig_scriptlets

%files
%license COPYING
%doc README.md
%config(noreplace) %{_sysconfdir}/signond.conf
%{_bindir}/signond
%{_bindir}/signonpluginprocess
%{_libdir}/libsignon-qt6.so*
%{_libdir}/libsignon-plugins.so*
%{_libdir}/libsignon-plugins-common.so*
%{_libdir}/libsignon-extension.so*
%{_libdir}/signon/
%{_datadir}/dbus-1/
%{_docdir}/signon/
%{_docdir}/libsignon-qt/
%{_docdir}/signon-plugins/
%{_docdir}/signon-plugins-dev/

%files devel
%{_includedir}/signon-qt6/
%{_includedir}/signond/
%{_includedir}/signon-plugins/
%{_includedir}/signon-extension/
%{_libdir}/libsignon-qt6.a
%{_libdir}/pkgconfig/libsignon-qt6.pc
%{_libdir}/pkgconfig/signond.pc
%{_libdir}/pkgconfig/signon-plugins.pc
%{_libdir}/pkgconfig/signon-plugins-common.pc
%{_libdir}/pkgconfig/SignOnExtension.pc
%{_libdir}/cmake/SignOnQt6/

%changelog
%autochangelog
