# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash cafb30cf36bc67c486911da05f04ddc8f2e2965540999078aeff7ed809d1803c

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global qt_module qtvirtualkeyboard

Name:           qt6-%{qt_module}
Version:        6.12.1
%global majmin %(echo %{version} | cut -d. -f1-2)
Release:        1%{?dist}
Summary:        Qt6 Virtual Keyboard component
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
BuildRequires:  hunspell-devel
BuildRequires:  qt6-qtbase-private-devel >= %{version}
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtsvg-devel
%{?_qt6:Requires: %{_qt6}%{?_isa} = %{_qt6_version}}

%description
Qt6 Virtual Keyboard component.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtbase-devel%{?_isa}
Requires:       qt6-qtdeclarative-devel%{?_isa}
Requires:       qt6-qtsvg-devel%{?_isa}
Requires:       hunspell-devel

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
