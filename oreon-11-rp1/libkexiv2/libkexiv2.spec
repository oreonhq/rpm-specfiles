# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7f4a9daa7bc050d8350ee4d5feb207121e31988de0c9883478d9fbde55bed927

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libkexiv2
Version:        26.08.3
Release:        1%{?dist}
Summary:        KDE wrapper around exiv2
License:        GPL-2.0-or-later
URL:            https://invent.kde.org/graphics/libkexiv2
Source0:        https://download.kde.org/stable/release-service/26.08.3/src/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  exiv2-devel
BuildRequires:  qt6-qtbase-devel

%description
A Qt library wrapping libexiv2 for reading and writing image metadata.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       exiv2-devel
Requires:       qt6-qtbase-devel
Provides:       cmake(KExiv2) = %{version}
Provides:       cmake(KExiv2Qt6) = %{version}

%description devel
Headers and CMake config files for libkexiv2.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON \
  -DQT_MAJOR_VERSION=6
%cmake_build

%install
%cmake_install

%find_lang %{name} --all-name --with-qt

%check
export QT_QPA_PLATFORM=offscreen
%ctest

%ldconfig_scriptlets

%files -f %{name}.lang
%license LICENSES/*
%doc README
%{_libdir}/libKExiv2Qt6.so.*

%files devel
%{_includedir}/KExiv2Qt6/
%{_includedir}/libkexiv2-qt6/
%{_libdir}/libKExiv2Qt6.so
%{_libdir}/cmake/KExiv2/
%{_libdir}/cmake/KExiv2Qt6/

%changelog
%autochangelog
