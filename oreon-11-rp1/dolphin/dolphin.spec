# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 8d73851ba561f81b9aa27bba53157a59d9eeaa548fd82f0c9c2167b5a7c4a65d

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           dolphin
Version:        26.08.3
Release:        2%{?dist}
Summary:        KDE file manager
License:        GPL-2.0-or-later
URL:            https://apps.kde.org/dolphin
Source0:        https://download.kde.org/stable/release-service/26.08.3/src/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  baloo-devel
BuildRequires:  baloo-widgets-devel
BuildRequires:  kcmutils-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kdoctools-devel
BuildRequires:  kfilemetadata-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kio-devel
BuildRequires:  knewstuff-devel
BuildRequires:  knotifications-devel
BuildRequires:  kparts-devel
BuildRequires:  ktextwidgets-devel
BuildRequires:  kuserfeedback-devel
BuildRequires:  phonon-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtmultimedia-devel
Requires:       kio-extras%{?_isa}

%description
Dolphin is the file manager for KDE Plasma.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kio-devel
Requires:       qt6-qtbase-devel

%description devel
Development files for %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
export LDFLAGS="%{?build_ldflags} -Wl,-z,stack-size=0x200000"
%cmake \
  -DBUILD_TESTING=OFF
%cmake_build

%install
%cmake_install
%oreon_autosplit

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*

%oreon_files devel

%changelog
%autochangelog
