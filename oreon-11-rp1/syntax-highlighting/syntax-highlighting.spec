# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 561d01001509299ad0578a02365e6bc714f2799724ac5980bc021c1ec2a44a67

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           syntax-highlighting
Version:        6.32.0
Release:        1%{?dist}
Summary:        Syntax highlighting engine for structured text and code
License:        MIT AND LGPL-2.0-or-later AND BSD-2-Clause AND BSD-3-Clause
URL:            https://invent.kde.org/frameworks/syntax-highlighting
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  perl
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

%description
A fast, syntax highlighting engine for structured text and code, used by Kate and other KDE applications.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KF6SyntaxHighlighting) = %{version}

%description devel
Headers and CMake config files for syntax-highlighting.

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
%{_libdir}/libKF6SyntaxHighlighting.so.6*
%{_bindir}/ksyntaxhighlighter6
%{_datadir}/org.kde.syntax-highlighting/
%{_qt6_archdatadir}/qml/org/kde/syntaxhighlighting/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6SyntaxHighlighting/

%changelog
%autochangelog
