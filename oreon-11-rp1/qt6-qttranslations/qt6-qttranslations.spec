# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5d537a0b849df9a0586fb20435ce232bc3e21e95025134f6ea8f5cc19622158a
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap


%global qt_module qttranslations
%global debug_package %{nil}

Summary: Qt6 translation catalogs
Name:    qt6-%{qt_module}
Version: 6.12.1
Release: 1%{?dist}

License: GPL-3.0-only WITH Qt-GPL-exception-1.0 AND GFDL-1.3-only
Url:     http://www.qt.io
%global majmin %(echo %{version} | cut -d. -f1-2)
%global  qt_version %(echo %{version} | cut -d~ -f1)

Source0: https://download.qt.io/official_releases/qt/%{majmin}/%{version}/submodules/%{qt_module}-everywhere-src-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: qt6-rpm-macros
BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: qt6-qtbase-devel >= %{version}
BuildRequires: qt6-qttools-devel >= %{version}
%{?_qt6:Requires: %{_qt6}%{?_isa} = %{_qt6_version}}

%description
Translation catalogs for Qt 6, used by Qt and Qt-based applications.

%prep
%oreon_sha256
%autosetup -n %{qt_module}-everywhere-src-%{qt_version} -p1

%build
%cmake_qt6
%cmake_build

%install
%cmake_install

%files
%license LICENSES/GPL* LICENSES/Qt-GPL*
%{_qt6_archdatadir}/sbom/%{qt_module}-%{qt_version}.spdx
%{_qt6_translationdir}/

%changelog
%autochangelog
