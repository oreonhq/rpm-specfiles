# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 837af59f2b950760a73eff81ccae817f7d3051183b447438dc610bb984a41691

Name: qtkeychain
Version: 0.18.0
Release: 1%{?dist}
Summary: Platform-independent Qt API for storing passwords
License: BSD-3-Clause
URL: https://github.com/frankosterfeld/qtkeychain
Source0: https://github.com/frankosterfeld/qtkeychain/archive/refs/tags/%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: gcc-c++
BuildRequires: qt6-qtbase-devel
BuildRequires: qt6-qttools-devel
BuildRequires: pkgconfig(libsecret-1)
BuildRequires: gettext

%description
QtKeychain stores passwords and other secret data in the system keychain.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%prep
%oreon_sha256
%autosetup -n qtkeychain-%{version} -p1

%build
%cmake \
  -DBUILD_WITH_QT5=OFF \
  -DBUILD_TRANSLATIONS=ON \
  -DLIBSECRET_SUPPORT=ON
%cmake_build

%install
%cmake_install
%ldconfig_scriptlets

%files
%license COPYING
%{_libdir}/libqt6keychain.so.1*
%dir %{_datadir}/qt6keychain/
%{_datadir}/qt6keychain/translations/

%files devel
%{_includedir}/qt6keychain/
%{_libdir}/libqt6keychain.so
%{_libdir}/cmake/Qt6Keychain/
%{_libdir}/pkgconfig/Qt6Keychain.pc

%changelog
%autochangelog
