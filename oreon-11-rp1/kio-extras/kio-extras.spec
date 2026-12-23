# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5ff1e1091b162cd02c226880a6af93e6908ab32993b420fbe8fc10718e168780

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kio-extras
Version:        26.08.3
Release:        1%{?dist}
Summary:        Additional KIO workers for KDE applications
License:        GPL-2.0-or-later
URL:            https://invent.kde.org/network/kio-extras
Source0:        https://download.kde.org/stable/release-service/26.08.3/src/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  bzip2-devel
BuildRequires:  clang
BuildRequires:  cmake
BuildRequires:  extra-cmake-modules
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  gperf
BuildRequires:  karchive-devel
BuildRequires:  kcmutils-devel
BuildRequires:  kcodecs-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kdoctools-devel
BuildRequires:  ki18n-devel
BuildRequires:  kio-devel
BuildRequires:  knotifications-devel
BuildRequires:  kwidgetsaddons-devel
BuildRequires:  libXcursor-devel
BuildRequires:  libimobiledevice-devel
BuildRequires:  libjpeg-turbo-devel
BuildRequires:  libkexiv2-devel
BuildRequires:  libplist-devel
BuildRequires:  libproxy-devel
BuildRequires:  libssh-devel
BuildRequires:  libtirpc-devel
BuildRequires:  ninja-build
BuildRequires:  openexr-devel
BuildRequires:  perl-interpreter
BuildRequires:  pkgconf
BuildRequires:  plasma-activities-devel
BuildRequires:  plasma-activities-stats-devel
BuildRequires:  qcoro-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  shared-mime-info
BuildRequires:  solid-devel
BuildRequires:  syntax-highlighting-devel
BuildRequires:  taglib-devel

%description
KIO workers for file searches, archives, thumbnails and remote files in
Dolphin and other KDE applications.

%package devel
Summary:        Development files for the KIO archive library
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kio-devel
Requires:       karchive-devel

%description devel
Headers and CMake files for the KIO archive library.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=OFF -DUSE_DBUS=ON
%cmake_build

%install
%cmake_install
%oreon_autosplit

%check
test -f %{buildroot}%{_libdir}/qt6/plugins/kf6/kio/kio_filenamesearch.so
test -f %{buildroot}%{_libdir}/qt6/plugins/kf6/kded/filenamesearchmodule.so
test -x %{buildroot}%{_datadir}/kio_filenamesearch/kio-filenamesearch-grep

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*

%oreon_files devel

%changelog
%autochangelog
