# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6651c5f7f801543d5b676719df9fec8053b0a6f5aba40b98ca0d2bee11136f30

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           gpgmepp
Version:        2.2.0
Release:        1%{?dist}
Summary:        C++ bindings for GPGME
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://gnupg.org/software/gpgme/index.html
Source0:        https://www.gnupg.org/ftp/gcrypt/gpgmepp/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(gpg-error)
BuildRequires:  pkgconfig(gpgme)

%description
Gpgmepp provides the C++ bindings for GnuPG Made Easy (GPGME).

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(Gpgmepp) = %{version}
Provides:       pkgconfig(gpgmepp) = %{version}

%description devel
Headers, CMake config, and pkg-config files for gpgmepp.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DENABLE_SHARED=ON \
  -DENABLE_STATIC=OFF
%cmake_build

%install
%cmake_install

%check
%ctest

%ldconfig_scriptlets

%files
%license COPYING COPYING.LESSER
%doc README
%{_libdir}/libgpgmepp.so.7*

%files devel
%{_includedir}/gpgme++/
%{_libdir}/libgpgmepp.so
%{_libdir}/cmake/Gpgmepp/
%{_libdir}/pkgconfig/gpgmepp.pc

%changelog
%autochangelog
