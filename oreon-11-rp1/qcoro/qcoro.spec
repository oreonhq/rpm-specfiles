# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4bff7513c5c8e301b66308df05795043b1792ed16381a484e5c990171b8ff19e

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           qcoro
Version:        0.13.0
Release:        1%{?dist}
Summary:        Qt C++ coroutine library
License:        MIT
URL:            https://qcoro.dvratil.cz
Source0:        https://github.com/danvratil/qcoro/archive/refs/tags/v%{version}/qcoro-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtwebsockets-devel
BuildRequires: dbus-daemon

%description
C++ coroutine library for Qt, used by KDE Plasma components.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtdeclarative-devel
Requires:       qt6-qtwebsockets-devel
Provides:       cmake(QCoro6) = %{version}
Provides:       cmake(QCoro6Core) = %{version}
Provides:       cmake(QCoro6DBus) = %{version}
Provides:       cmake(QCoro6Network) = %{version}
Provides:       cmake(QCoro6Qml) = %{version}
Provides:       cmake(QCoro6Quick) = %{version}
Provides:       cmake(QCoro6WebSockets) = %{version}
Provides:       cmake(QCoro6Coro) = %{version}

%description devel
Headers and CMake config files for qcoro.

%prep
%oreon_sha256
%autosetup -n qcoro-%{version} -p1

%build
%cmake \
  -DBUILD_SHARED_LIBS=ON \
  -DQCORO_BUILD_EXAMPLES=OFF \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install
%oreon_autosplit
main=%{_builddir}/%{name}.files
devel=%{_builddir}/%{name}-devel.files
grep -E '/mkspecs/' "$main" >> "$devel" || true
grep -Ev '/mkspecs/' "$main" > "$main.new"
mv "$main.new" "$main"

%check
export QT_QPA_PLATFORM=offscreen
%ctest

%ldconfig_scriptlets

%oreon_files
%license LICENSE
%doc README.md

%oreon_files devel

%changelog
%autochangelog
