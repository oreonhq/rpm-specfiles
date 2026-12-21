# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3c6290ff5bfeab981bb48b2951703761f1dbea640cb637beb3560d5fefb0e0b3

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           qgpgme
Version:        2.2.0
Release:        1%{?dist}
Summary:        Qt 6 bindings for GPGME
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://gnupg.org/software/gpgme/index.html
Source0:        https://www.gnupg.org/ftp/gcrypt/qgpgme/%{name}-%{version}.tar.xz
Patch0:         0001-Avoid-assertion-on-empty-string-or-trailing-delimite.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  doxygen
BuildRequires:  cmake(Gpgmepp)
BuildRequires:  qt6-qtbase-devel
BuildRequires:  pkgconfig(gpg-error)

%description
QGpgME provides Qt 6 bindings for GnuPG Made Easy (GPGME).

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       gpgmepp-devel
Provides:       cmake(QGpgmeQt6) = %{version}

%description devel
Headers and CMake config for the Qt 6 QGpgME library.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_WITH_QT6=ON \
  -DBUILD_WITH_QT5=OFF
%cmake_build

%install
%cmake_install

%check
%ctest

%ldconfig_scriptlets

%files
%license COPYING
%doc README
%{_libdir}/libqgpgmeqt6.so.15*

%files devel
%{_includedir}/qgpgme-qt6/
%{_libdir}/libqgpgmeqt6.so
%{_libdir}/cmake/QGpgmeQt6/

%changelog
%autochangelog
