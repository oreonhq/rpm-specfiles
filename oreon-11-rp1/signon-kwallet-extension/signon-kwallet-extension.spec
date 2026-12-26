# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 12488ead5a326a2d120009f86038fce64d71b9b0a88b7f35f0f61a9016f2eec4

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           signon-kwallet-extension
Version:        26.12.0
Release:        1%{?dist}
Summary:        KWallet integration for signond
License:        LGPL-2.0-or-later
URL:            https://invent.kde.org/network/signon-kwallet-extension
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  kwallet-devel
BuildRequires:  signond-devel

%description
A signond extension that stores credentials in KWallet.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install
%oreon_filelist

%check
export QT_QPA_PLATFORM=offscreen
%ctest

%oreon_files
%license COPYING

%changelog
%autochangelog
