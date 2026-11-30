# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f74fcb857e52613095d9b264ac6e8ddf0eca326c884e8c83fd536e70b111241a

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kfilemetadata
Version:        6.32.0
Release:        1%{?dist}
Summary:        Framework for file metadata extraction
License:        LGPL-2.1-only AND LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/kfilemetadata
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  libattr-devel
BuildRequires:  ebook-tools-devel
BuildRequires:  exiv2-devel
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  karchive-devel
BuildRequires:  kcodecs-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kdegraphics-mobipocket-devel
BuildRequires:  ki18n-devel
BuildRequires:  libepubgen-devel
BuildRequires:  poppler-devel
BuildRequires:  poppler-qt6-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  taglib-devel

%description
KDE Frameworks library for extracting and writing file metadata, with every supported extractor enabled.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtbase-devel
Provides:       cmake(KF6FileMetaData) = %{version}

%description devel
Headers and CMake config files for kfilemetadata.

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
export QT_QPA_PLATFORM=offscreen
%ctest

%ldconfig_scriptlets

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_bindir}/kfilemetadata_dump6
%{_libdir}/libKF6FileMetaData.so.6*
%{_libdir}/qt6/plugins/kf6/kfilemetadata/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6FileMetaData/

%changelog
%autochangelog
