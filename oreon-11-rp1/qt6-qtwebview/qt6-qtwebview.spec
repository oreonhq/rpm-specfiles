# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4b42a261247b0c6188216d026754c2c779f622a1e5cca5b863339e36c1332798

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global qt_module qtwebview

Name:           qt6-%{qt_module}
Version:        6.12.1
%global majmin %(echo %{version} | cut -d. -f1-2)
Release:        1%{?dist}
Summary:        Qt6 WebView component
License:        LGPL-2.1-only AND LGPL-3.0-only AND GPL-3.0-only WITH Qt-GPL-exception-1.0
URL:            https://www.qt.io
Source0:        https://download.qt.io/official_releases/qt/%{majmin}/%{version}/submodules/%{qt_module}-everywhere-src-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  qt6-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  pkgconf
BuildRequires:  qt6-qtbase-private-devel >= %{version}
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtwebengine-devel
%{?_qt6:Requires: %{_qt6}%{?_isa} = %{_qt6_version}}

%description
Qt6 WebView component for displaying web content in QML applications.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtbase-devel%{?_isa}
Requires:       qt6-qtwebengine-devel%{?_isa}

%description devel
Development files for %{name}.

%prep
%oreon_sha256
%autosetup -n %{qt_module}-everywhere-src-%{version} -p1

%build
%cmake_qt6 \
  -DQT_BUILD_EXAMPLES:BOOL=OFF
%cmake_build

%install
%cmake_install
rm -rf %{buildroot}%{_prefix}/tests
%oreon_autosplit \
  'skip:%{_qt6_libdir}/*.prl' \
  'skip:%{_qt6_archdatadir}/mkspecs/modules/*' \
  'skip:%{_qt6_libdir}/qt6/modules/*' \
  'skip:%{_qt6_libdir}/qt6/metatypes/*'

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*

%oreon_files devel
%{_qt6_libdir}/*.prl
%{_qt6_archdatadir}/mkspecs/modules/*
%{_qt6_libdir}/qt6/modules/*
%{_qt6_libdir}/qt6/metatypes/*

%changelog
%autochangelog
