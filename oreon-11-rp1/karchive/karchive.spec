# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 30687d9be0aea05a4ef887212abd91d7c4337cb9f166610f98eac2b01407fb1f

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           karchive
Version:        6.32.0
Release:        1%{?dist}
Summary:        Qt addon for reading and writing archive formats
License:        LGPL-2.0-or-later AND LGPL-2.1-or-later AND BSD-2-Clause AND Apache-2.0 AND CC0-1.0
URL:            https://invent.kde.org/frameworks/karchive
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(liblzma)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pkgconfig(openssl)

%description
KDE Frameworks library offering easy access to numerous archive formats, including zip, tar, gz, bz2, xz and zstd.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6Archive) = %{version}

%description devel
Headers and CMake config files for karchive.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install

%find_lang %{name} --all-name --with-qt

%check
%ctest

%ldconfig_scriptlets

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_libdir}/libKF6Archive.so.6*
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6Archive/

%changelog
%autochangelog
