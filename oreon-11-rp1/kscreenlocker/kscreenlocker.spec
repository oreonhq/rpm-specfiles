# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e8fac565c4d97a2805ebb89991f8fc67329bad74f4999cb3c722fe5848875393

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kscreenlocker
Version:        6.8.4
Release:        1%{?dist}
Summary:        Secure lock screen architecture for Plasma
License:        GPL-2.0-or-later AND (GPL-2.0-only OR GPL-3.0-only)
URL:            https://invent.kde.org/plasma/kscreenlocker
Source0:        https://download.kde.org/stable/plasma/6.8.4/%{name}-%{version}.tar.xz
Patch0:         kscreenlocker-pam-wrapper-cmake.patch
Source1:        kde.pam

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kcmutils-devel
BuildRequires:  kcrash-devel
BuildRequires:  kglobalaccel-devel
BuildRequires:  ki18n-devel
BuildRequires:  kidletime-devel
BuildRequires:  kio-devel
BuildRequires:  knotifications-devel
BuildRequires:  ksvg-devel
BuildRequires:  kxmlgui-devel
BuildRequires:  layer-shell-qt-devel
BuildRequires:  libkscreen-devel
BuildRequires:  libplasma-devel
BuildRequires:  pam-devel
BuildRequires:  pam_wrapper-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires: dbus-daemon
BuildRequires: xwayland-run
%description
Library and components that implement a secure lock screen for Plasma.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KScreenLocker) = %{version}

%description devel
Headers and CMake config files for kscreenlocker.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install
install -d %{buildroot}%{_prefix}/lib/pam.d
install -m644 %{SOURCE1} %{buildroot}%{_prefix}/lib/pam.d/kde
%oreon_autosplit


%check
dbus-run-session -- wlheadless-run -- ctest --test-dir %{__cmake_builddir} --output-on-failure --force-new-ctest-process %{?_smp_mflags} -E "(kscreenlocker-kill|ksmserver-ksld)Test"

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*

%oreon_files devel

%changelog
%autochangelog
