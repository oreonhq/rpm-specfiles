# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 658a28d2c622b6da5271544043a5b7b3e09881be8516a23efc11c43971b4b046

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           nuspell
Version:        5.1.9
Release:        1%{?dist}
Summary:        Fast and safe spellchecking library
License:        LGPL-3.0-or-later
URL:            https://nuspell.github.io
Source0:        https://github.com/nuspell/nuspell/archive/v%{version}.tar.gz
Source1:        nuspell.1
Patch0:         nuspell-man-without-pandoc.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  cmake(Catch2)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(icu-i18n)
BuildRequires:  doxygen
BuildRequires:  graphviz

%description
Nuspell is a fast and safe spelling checker software program. It is designed
for languages with rich morphology and complex word compounding.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(nuspell) = %{version}
Provides:       cmake(Nuspell) = %{version}

%description devel
Headers, pkg-config, and CMake config for nuspell.

%prep
%oreon_sha256
%autosetup -p1
cp -a %{SOURCE1} docs/nuspell.1

%build
%cmake \
  -DBUILD_SHARED_LIBS=ON \
  -DBUILD_TESTING=ON \
  -DBUILD_TOOLS=ON \
  -DBUILD_DOCS=ON \
  -DBUILD_MAN=ON \
  -DBUILD_API_DOCS=ON
%cmake_build

%install
%cmake_install

%check
%ctest

%ldconfig_scriptlets

%files
%license COPYING.LESSER COPYING
%doc README.md
%{_bindir}/nuspell
%{_libdir}/libnuspell.so.5*
%{_mandir}/man1/nuspell.1*
%{_docdir}/nuspell/

%files devel
%{_includedir}/nuspell/
%{_libdir}/libnuspell.so
%{_libdir}/pkgconfig/nuspell.pc
%{_libdir}/cmake/nuspell/

%changelog
%autochangelog
