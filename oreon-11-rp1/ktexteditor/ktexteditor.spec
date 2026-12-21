# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 13d906ecac31158eb68a6d6315a64948a3e79282d6c9316e82fc38c86640d084

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           ktexteditor
Version:        6.32.0
Release:        1%{?dist}
Summary:        Full text editor component
License:        LGPL-2.0-or-later AND (LGPL-2.0-only OR LGPL-3.0-only)
URL:            https://invent.kde.org/frameworks/ktexteditor
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  editorconfig-devel
BuildRequires:  karchive-devel
BuildRequires:  kauth-devel
BuildRequires:  kconfig-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  kparts-devel
BuildRequires:  ktextwidgets-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtspeech-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  sonnet-devel
BuildRequires:  syntax-highlighting-devel
BuildRequires: dbus-daemon

%description
KDE Frameworks full text editor component.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kparts-devel
Requires:       syntax-highlighting-devel
Provides:       cmake(KF6TextEditor) = %{version}

%description devel
Headers and CMake config files for ktexteditor.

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
dbus-run-session -- ctest --test-dir %{__cmake_builddir} --output-on-failure --force-new-ctest-process -E "katedocument_test" -j1

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*
%doc README.md

%oreon_files devel

%changelog
%autochangelog
