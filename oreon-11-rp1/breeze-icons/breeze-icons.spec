# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3e14087f180ece104dbf9cb23f2c7140759b9dd7c35d8d9defdfcfdee538628f

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           breeze-icons
Version:        6.32.0
Release:        1%{?dist}
Summary:        Breeze icon theme
License:        LGPL-3.0-or-later
URL:            https://invent.kde.org/frameworks/breeze-icons
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  python3-lxml
BuildRequires:  qt6-qtbase-devel
Requires:       hicolor-icon-theme

%description
The Breeze icon theme used by the Plasma desktop and KDE applications,
including the breeze and breeze-dark variants.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6BreezeIcons) = %{version}

%description devel
The KF6BreezeIcons library and headers for embedding Breeze icons in
applications.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBINARY_ICONS_RESOURCE=ON \
  -DWITH_ICON_GENERATION=ON \
  -DWITH_ICONS_LIBRARY=ON \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install

%ldconfig_scriptlets

%files
%license COPYING.LIB COPYING-ICONS
%doc README.md
%{_datadir}/icons/breeze/
%{_datadir}/icons/breeze-dark/
%{_libdir}/libKF6BreezeIcons.so.6*

%files devel
%{_includedir}/KF6/BreezeIcons/
%{_libdir}/libKF6BreezeIcons.so
%{_libdir}/cmake/KF6BreezeIcons/

%changelog
%autochangelog
