# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash eade144d1e197b883529f7e262035134d7ff46b859d0beff34ab778cb5ef683b

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kded
Version:        6.32.0
Release:        1%{?dist}
Summary:        Extensible central daemon of KDE workspaces
License:        LGPL-2.1-only AND LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/kded
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kdoctools-devel
BuildRequires:  kservice-devel
BuildRequires:  qt6-qtdeclarative-devel

%description
KDE Frameworks daemon that loads and runs workspace service modules.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6KDED) = %{version}

%description devel
Headers and CMake config files for kded.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install

%check
export QT_QPA_PLATFORM=offscreen
%ctest

%files
%license LICENSES/*
%doc README.md
%{_bindir}/kded6
%{_datadir}/qlogging-categories6/
%{_datadir}/dbus-1/
%{_userunitdir}/

%files devel
%{_includedir}/KF6/
%{_libdir}/cmake/KF6KDED/

%changelog
%autochangelog
