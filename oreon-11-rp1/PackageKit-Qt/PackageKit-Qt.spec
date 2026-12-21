# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash bbb8398d0f98c46e2ed7fd3ce526d4f7fc8476f5a449e89269f01b1bc751c4ad

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           PackageKit-Qt
Version:        1.1.4
Release:        1%{?dist}
Summary:        Qt 6 support library for PackageKit
License:        LGPL-2.1-only
URL:            https://github.com/PackageKit/PackageKit-Qt
Source0:        https://github.com/PackageKit/PackageKit-Qt/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  qt6-qtbase-devel
BuildRequires:  PackageKit

Requires:       PackageKit

%description
PackageKit-Qt is a Qt 6 library for talking to the PackageKit daemon over
D-Bus.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtbase-devel
Requires:       PackageKit

%description devel
Headers, pkgconfig and CMake files for PackageKit-Qt.

%prep
%oreon_sha256
%autosetup -n PackageKit-Qt-%{version} -p1

%build
%cmake
%cmake_build

%install
%cmake_install
%oreon_autosplit

%oreon_files
%license COPYING

%oreon_files devel

%changelog
%autochangelog
