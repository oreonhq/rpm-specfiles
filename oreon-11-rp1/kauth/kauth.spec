# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5bcdb298a2ee84bca93a989247fd6d6e34a1e1029caae17705a85b8ac4dbe837

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kauth
Version:        6.32.0
Release:        2%{?dist}
Summary:        Execute actions as a privileged user
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/kauth
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz
Patch0:         failing-test.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  kcoreaddons-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  polkit-qt-1-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qttools-devel
BuildRequires: dbus-daemon

%description
KDE Frameworks library for executing privileged actions through a helper and PolicyKit.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kcoreaddons-devel
Provides:       cmake(KF6Auth) = %{version}

%description devel
Headers and CMake config files for kauth.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DKDE_INSTALL_LIBEXECDIR:PATH=%{_libexecdir} \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install
%oreon_autosplit

%check
export QT_QPA_PLATFORM=offscreen
dbus-run-session -- ctest --test-dir %{__cmake_builddir} --output-on-failure --force-new-ctest-process %{?_smp_mflags} -E KAuthHelperTest

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*
%doc README.md

%oreon_files devel

%changelog
%autochangelog
