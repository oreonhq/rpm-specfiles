# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ed34efdf7c11d1d1d436648902ffbd822d2b8f550087a3842d9bd1bfb974432b

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kuserfeedback
Version:        6.33.0
Release:        1%{?dist}
Summary:        Framework for collecting user feedback
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/kuserfeedback
Source0:        https://download.kde.org/stable/frameworks/6.33/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules >= 6.33.0
BuildRequires:  pkgconf
BuildRequires:  bison
BuildRequires:  flex
BuildRequires:  gettext
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

%description
KUserFeedback allows applications to collect user feedback and telemetry with user consent, including QML bindings and widgets.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6UserFeedback) = %{version}

%description devel
Headers and CMake config files for kuserfeedback.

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
%ctest -E openglinfosourcetest

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*
%doc README.md

%oreon_files devel

%changelog
%autochangelog
