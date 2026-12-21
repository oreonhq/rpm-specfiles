# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 298069eab84d34b909fc271d818b0762c6c63cc8490f2d8b0fe48dc0d8804b5c

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kimageformats
Version:        6.32.0
Release:        1%{?dist}
Summary:        Image format plugins for Qt6
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/kimageformats
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  karchive-devel
BuildRequires:  libavif-devel
BuildRequires:  libheif-devel
BuildRequires:  libjxl-devel
BuildRequires:  LibRaw-devel
BuildRequires:  openexr-devel
BuildRequires:  openjpeg-devel
BuildRequires:  qt6-qtbase-devel

%description
Plugins that add extra image format support to Qt6, including AVIF, HEIF, JPEG-XL, RAW and OpenEXR.

Provides:       cmake(KF6ImageFormats) = %{version}

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DKIMAGEFORMATS_HEIF=ON \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install
%oreon_filelist

%check
export QT_QPA_PLATFORM=offscreen
%ctest -E "kimageformats-(write-(exr|hej2)|read-(dds|hej2|xcf|avci|heif))"

%oreon_files
%license LICENSES/*
%doc README.md

%changelog
%autochangelog
