# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b65f32c44bd126cea5e1b5a6eb7cb0eb517277cb8de06675fa6be624b7da381a

Name: kquickimageeditor
Version: 0.7.0.1
Release: 1%{?dist}
Summary: QtQuick image editor components
License: LGPL-2.1-or-later
URL: https://invent.kde.org/libraries/kquickimageeditor
Source0: https://download.kde.org/stable/kquickimageeditor/kquickimageeditor-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: gcc-c++
BuildRequires: extra-cmake-modules
BuildRequires: qt6-qtbase-devel
BuildRequires: qt6-qtdeclarative-devel
BuildRequires: qt6-qtshadertools-devel
BuildRequires: kconfig-devel
BuildRequires: pkgconfig(libhwy)

%description
KQuickImageEditor provides QtQuick components for image editing.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%prep
%oreon_sha256
%autosetup -n kquickimageeditor-%{version} -p1

%build
%cmake -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install

%check
%ctest

%files
%license LICENSES/*
%{_libdir}/libKQuickImageEditor.so.0*
%dir %{_qt6_qmldir}/org/
%dir %{_qt6_qmldir}/org/kde/
%{_qt6_qmldir}/org/kde/kquickimageeditor/

%files devel
%{_includedir}/KQuickImageEditor/
%{_libdir}/libKQuickImageEditor.so
%{_libdir}/cmake/KQuickImageEditor/

%changelog
%autochangelog
