# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 48d0be87b260056a65a9056a9be7e190b67a508540ebcb1fc18a67349cca0177

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           appmenu-gtk-module
Version:        25.04
Release:        1%{?dist}
Summary:        GTK module for application menus
License:        LGPL-3.0-only
URL:            https://gitlab.com/vala-panel-project/vala-panel-appmenu
Source0:        https://gitlab.com/vala-panel-project/vala-panel-appmenu/-/archive/%{version}/vala-panel-appmenu-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  gcc
BuildRequires:  pkgconf
BuildRequires:  gtk2-devel
BuildRequires:  gtk3-devel
BuildRequires:  systemd-devel

%description
A GTK module that exports application menus for the desktop.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Development files for appmenu-gtk-module.

%prep
%oreon_sha256
%autosetup -n vala-panel-appmenu-%{version} -p1

%build
pushd subprojects/appmenu-gtk-module
%meson
%meson_build
popd

%install
pushd subprojects/appmenu-gtk-module
%meson_install
popd

%ldconfig_scriptlets

%files
%license subprojects/appmenu-gtk-module/LICENSE
%doc subprojects/appmenu-gtk-module/README.md
%{_libdir}/libappmenu-gtk2-parser.so.*
%{_libdir}/libappmenu-gtk3-parser.so.*
%{_libdir}/gtk-2.0/
%{_libdir}/gtk-3.0/
%{_datadir}/glib-2.0/schemas/
%{_userunitdir}/

%files devel
%{_includedir}/appmenu-gtk-parser/
%{_libdir}/libappmenu-gtk2-parser.so
%{_libdir}/libappmenu-gtk3-parser.so
%{_libdir}/pkgconfig/appmenu-gtk*.pc

%changelog
%autochangelog

