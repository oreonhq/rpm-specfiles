# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 431b6cb8c419576ed86d38a2488db35c26b720abf7b6f9bc2cfd28056229a10d

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kdoctools
Version:        6.32.0
Release:        1%{?dist}
Summary:        Documentation generation from DocBook
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/kdoctools
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  docbook-style-xsl
BuildRequires:  gettext
BuildRequires:  libxml2
BuildRequires:  perl
BuildRequires:  perl-URI
BuildRequires:  karchive-devel
BuildRequires:  ki18n-devel
BuildRequires:  libxslt-devel
BuildRequires:  qt6-qttools-devel
Requires:       docbook-style-xsl
Requires:       libxml2

%description
KDE Frameworks tools and stylesheets for generating documentation from DocBook.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6DocTools) = %{version}

%description devel
Headers and CMake config files for kdoctools.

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
%{_bindir}/meinproc6
%{_bindir}/checkXML6
%{_libdir}/libKF6DocTools.so.6*
%{_bindir}/docbookl10nhelper
%{_datadir}/kf6/kdoctools/
%{_datadir}/doc/HTML/*/kdoctools6-common/
%{_mandir}/man1/checkXML6.1*
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6DocTools/

%changelog
%autochangelog
