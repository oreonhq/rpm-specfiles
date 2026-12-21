# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 58c91b163ccc680bf04e2b72112eafef623d51b8b74eec14ab4faad109691612

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kdav
Version:        6.32.0
Release:        1%{?dist}
Summary:        DAV protocol library
License:        LGPL-2.0-or-later
URL:            https://invent.kde.org/frameworks/kdav
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kcoreaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel
BuildRequires: xwayland-run
%description
KDE Frameworks library for accessing DAV services.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kcoreaddons-devel
Provides:       cmake(KF6DAV) = %{version}

%description devel
Headers and CMake config files for kdav.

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
wlheadless-run -- ctest --test-dir %{__cmake_builddir} --output-on-failure --force-new-ctest-process %{?_smp_mflags} -E "davitemfetchjob"

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*
%doc README.md

%oreon_files devel

%changelog
%autochangelog
