# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash cebe4d33d23ee3125191ea11130db41f19d4fb9d82fea8c50518906a7ca5279a

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           union
Version:        6.8.3
Release:        1%{?dist}
Summary:        Style engine for KDE Plasma
License:        LGPL-2.1-only OR LGPL-3.0-only
URL:            https://invent.kde.org/plasma/union
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  breeze-devel
BuildRequires:  cxx-rust-cssparser-devel
BuildRequires:  kcolorscheme-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kirigami-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtshadertools-devel
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  zlib-devel

%description
A style engine for KDE Plasma applications and workspaces.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(Union) = %{version}

%description devel
Headers and CMake config files for union.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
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
%doc README.md
%{_bindir}/
%{_libdir}/libUnion.so.*
%{_libdir}/qt6/plugins/styles/
%{_libdir}/qt6/plugins/union/
%{_libdir}/qt6/plugins/kf6/kirigami/platform/
%{_qt6_archdatadir}/qml/org/kde/kirigami/styles/org.kde.union/
%{_datadir}/kstyle/themes/
%{_datadir}/union/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/union/
%{_libdir}/libUnion.so
%{_libdir}/cmake/Union/

%changelog
%autochangelog
