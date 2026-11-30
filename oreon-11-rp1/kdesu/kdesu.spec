# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash db3f46d8f293be7e2d4ccf6dd3da724b691fb6f816bd96352f65a72ed838c08a

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kdesu
Version:        6.32.0
Release:        1%{?dist}
Summary:        Framework for running commands as root
License:        GPL-2.0-only
URL:            https://invent.kde.org/frameworks/kdesu
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kpty-devel
BuildRequires:  qt6-qttools-devel

%description
KDE Frameworks library for running commands with elevated privileges.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kpty-devel
Provides:       cmake(KF6Su) = %{version}

%description devel
Headers and CMake config files for kdesu.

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
%{_libdir}/libKF6Su.so.6*
%{_libexecdir}/kf6/kdesu_stub
%{_libexecdir}/kf6/kdesud
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6Su/

%changelog
%autochangelog
