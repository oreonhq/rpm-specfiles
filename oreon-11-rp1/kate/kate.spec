# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 960f769992343107917b85f73513ac3e1701928014532faa50b6085436ec5e0b

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kate
Version:        26.12.0
Release:        1%{?dist}
Summary:        KDE advanced text editor
License:        LGPL-2.1-or-later
URL:            https://apps.kde.org/kate
Source0:        https://download.kde.org/stable/release-service/26.12.0/src/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  karchive-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kdoctools-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kio-devel
BuildRequires:  knewstuff-devel
BuildRequires:  ktexteditor-devel
BuildRequires:  ktextwidgets-devel
BuildRequires:  kuserfeedback-devel
BuildRequires:  kwallet-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qtkeychain-devel
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}
Requires:       konsole

%description
Kate is a multi-document, multi-view text editor by KDE.

%package libs
Summary:        Shared libraries for Kate and KWrite

%description libs
Shared libraries used by Kate and KWrite.

%package -n kwrite
Summary:        KDE lightweight text editor
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n kwrite
KWrite is a lightweight text editor by KDE.

%prep
%oreon_sha256
%autosetup -p1

%build
export CFLAGS="%{?build_cflags} -D_GNU_SOURCE"
%cmake \
  -DBUILD_TESTING=OFF
%cmake_build

%install
%cmake_install
%oreon_autosplit \
  libs:%{_libdir}/libkateprivate.so* \
  kwrite:%{_bindir}/kwrite \
  kwrite:%{_datadir}/applications/org.kde.kwrite.desktop \
  kwrite:%{_datadir}/metainfo/org.kde.kwrite.appdata.xml \
  kwrite:%{_datadir}/icons/hicolor/*/apps/kwrite.*

%ldconfig_scriptlets libs

%oreon_files
%license LICENSES/*

%oreon_files libs

%oreon_files -n kwrite

%changelog
%autochangelog
