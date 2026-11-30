# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ea5d978c66332fd377f97d683b4c3902133f22b7aec586fcc9e810307f2f1f38

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kdegraphics-mobipocket
Version:        26.08.3
Release:        1%{?dist}
Summary:        Library and tools for Mobipocket documents
License:        GPL-2.0-or-later
URL:            https://invent.kde.org/graphics/kdegraphics-mobipocket
Source0:        https://download.kde.org/stable/release-service/26.08.3/src/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kio-devel
BuildRequires:  qt6-qt5compat-devel
BuildRequires:  qt6-qtdeclarative-devel

%description
A library and tools for Mobipocket e-book files, used by KDE applications.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       qt6-qtbase-devel
Provides:       cmake(QMobipocket) = %{version}

%description devel
Headers and CMake config files for kdegraphics-mobipocket.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON \
  -DBUILD_WITH_QT6=ON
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
%{_bindir}/mobidump
%{_libdir}/libQMobipocket6.so.*

%files devel
%{_includedir}/QMobipocket6/
%{_includedir}/QMobipocket/
%{_libdir}/libQMobipocket6.so
%{_libdir}/cmake/QMobipocket/
%{_libdir}/cmake/QMobipocket6/

%changelog
%autochangelog
