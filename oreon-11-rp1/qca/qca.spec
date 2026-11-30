# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d4a2b3aa0272d73ea0c4cd2140960177fa34ddc2030e59a48ecfb80c757572c3

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           qca
Version:        2.3.12
Release:        1%{?dist}
Summary:        Qt Cryptographic Architecture
License:        LGPL-2.1-or-later
URL:            https://userbase.kde.org/QCA
Source0:        https://download.kde.org/stable/qca/%{version}/qca-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Core5Compat)
BuildRequires:  pkgconfig(libcrypto)
BuildRequires:  pkgconfig(nss)
BuildRequires:  pkgconfig(libsasl2)
BuildRequires:  pkgconfig(libpkcs11-helper-1)
BuildRequires:  pkgconfig(libgcrypt)

%description
QCA is a library that provides an easy API for cryptographic features in
Qt applications, including a plugin system for cryptographic providers.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(Qca-qt6) = %{version}
Provides:       pkgconfig(qca2-qt6) = %{version}

%description devel
Headers, pkg-config, and CMake config for QCA built with Qt 6.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_WITH_QT6=ON \
  -DBUILD_TESTS=ON \
  -DBUILD_TOOLS=ON \
  -DBUILD_PLUGINS=all \
  -DLIB_INSTALL_DIR=%{_libdir} \
  -DQCA_PLUGINS_INSTALL_DIR=%{_libdir}/qt6/plugins \
  -DQCA_FEATURE_INSTALL_DIR=%{_libdir}/qt6/mkspecs/features \
  -DQCA_INCLUDE_INSTALL_DIR=%{_includedir}/Qca-qt6 \
  -DQCA_MAN_INSTALL_DIR=%{_mandir}
%cmake_build

%install
%cmake_install

%check
%ctest

%ldconfig_scriptlets

%files
%license COPYING
%doc README
%{_libdir}/libqca-qt6.so.2*
%{_libdir}/qt6/plugins/crypto/
%{_bindir}/qcatool-qt6
%{_bindir}/mozcerts-qt6
%{_mandir}/man1/qcatool-qt6.1*

%files devel
%{_includedir}/Qca-qt6/
%{_libdir}/libqca-qt6.so
%{_libdir}/pkgconfig/qca2-qt6.pc
%{_libdir}/cmake/Qca-qt6/
%{_libdir}/qt6/mkspecs/features/crypto.prf

%changelog
%autochangelog
