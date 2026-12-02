# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash fe627df1797fa92a24e53a7f33de07111c7556070028d39f258035a0c3bdb5df

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check

Name:           kcrash
Version:        6.32.0
Release:        1%{?dist}
Summary:        Graceful handling of application crashes
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/kcrash
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  kcoreaddons-devel
BuildRequires:  qt6-qttools-devel

%description
KDE Frameworks library for intercepting and handling application crashes.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6Crash) = %{version}

%description devel
Headers and CMake config files for kcrash.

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
%if %{with check}
%ctest
%endif

%ldconfig_scriptlets

%files
%license LICENSES/*
%doc README.md
%{_libdir}/libKF6Crash.so.6*
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6Crash/

%changelog
%autochangelog
