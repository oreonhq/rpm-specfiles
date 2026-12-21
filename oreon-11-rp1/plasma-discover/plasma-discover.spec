# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash cfb851d648d634622ed7df686110678ecd915bc893f0dda5a59a4f94c4258807

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           plasma-discover
Version:        6.8.3
Release:        2%{?dist}
Summary:        KDE Plasma application manager
License:        (GPL-2.0-only OR GPL-3.0-only) AND (LGPL-2.1-only OR LGPL-3.0-only)
URL:            https://apps.kde.org/discover
Source0:        https://download.kde.org/stable/plasma/6.8.3/discover-%{version}.tar.xz
Patch0:         0001-pk-wait-for-packagekitd-roles-before-fetching-local-package-details.patch

Provides:       discover = %{version}-%{release}

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  appstream-qt-devel
BuildRequires:  attica-devel
BuildRequires:  flatpak-devel
BuildRequires:  karchive-devel
BuildRequires:  kauth-devel
BuildRequires:  kcmutils-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kidletime-devel
BuildRequires:  kio-devel
BuildRequires:  kirigami-addons-devel
BuildRequires:  kirigami-devel
BuildRequires:  kitemmodels-devel
BuildRequires:  knewstuff-devel
BuildRequires:  knotifications-devel
BuildRequires:  kstatusnotifieritem-devel
BuildRequires:  kuserfeedback-devel
BuildRequires:  kxmlgui-devel
BuildRequires:  PackageKit-Qt-devel
BuildRequires:  purpose-devel
BuildRequires:  qcoro-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtwebview-devel
Requires:       kirigami-addons
Requires:       purpose
Requires:       PackageKit

%description
Discover helps users find and install applications, games, and tools in KDE Plasma.

%prep
%oreon_sha256
%autosetup -n discover-%{version} -p1

%build
%cmake \
  -DBUILD_TESTING=OFF \
  -DBUILD_PackageKitBackend=ON
%cmake_build

%install
%cmake_install
%oreon_filelist

%oreon_files
%license LICENSES/*

%changelog
%autochangelog
