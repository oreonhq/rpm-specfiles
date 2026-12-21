# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3b9be65d4f30e372bc9b77321da5a31dec9fe997a946a6a8a03b64377856ab38

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kxmlgui
Version:        6.32.0
Release:        1%{?dist}
Summary:        Framework for managing menu and toolbar actions
License:        LGPL-2.1-only AND LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/kxmlgui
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
BuildRequires:  kconfigwidgets-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kglobalaccel-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kitemviews-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

BuildRequires:  python3-devel
BuildRequires:  python3-build
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel
BuildRequires:  cmake(Shiboken6)
BuildRequires:  cmake(PySide6)
BuildRequires: dbus-daemon
BuildRequires: breeze-icons

%description
KDE Frameworks library for managing menu and toolbar actions in applications.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kconfigwidgets-devel
Requires:       kiconthemes-devel
Requires:       kconfig-devel
Requires:       kguiaddons-devel
Provides:       cmake(KF6XmlGui) = %{version}

%description devel
Headers and CMake config files for kxmlgui.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install
%oreon_autosplit


%check
export QT_QPA_PLATFORM=offscreen
dbus-run-session -- ctest --test-dir %{__cmake_builddir} --output-on-failure --force-new-ctest-process %{?_smp_mflags}

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*
%doc README.md

%oreon_files devel

%changelog
%autochangelog
