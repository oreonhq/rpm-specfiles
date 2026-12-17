# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 0aa1cc6fccad1a3d326c01a793597d2c7cc9c81a9da2c2dd37e5d0bab04f2300

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%if "%{_lib}" == "lib64"
%global pyside_lib_suffix 64
%else
%global pyside_lib_suffix %{nil}
%endif

Name:           shiboken6
Version:        6.12.1
Release:        1%{?dist}
Summary:        Python binding generator for C++ libraries
License:        LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only AND GPL-3.0-only WITH Qt-GPL-exception-1.0 AND BSD-3-Clause
URL:            https://wiki.qt.io/Qt_for_Python
Source0:        https://download.qt.io/official_releases/QtForPython/pyside6/PySide6-%{version}-src/pyside-setup-everywhere-src-%{version}.tar.xz
Patch0:         pyside-setup-split-build.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  clang-devel
BuildRequires:  llvm-devel
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  python3-devel
BuildRequires:  cmake(Qt6Core)

%description
Shiboken is a binding generator that can generate Python bindings for any
C++ library, and the support library those bindings use.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       python3-devel
Provides:       cmake(Shiboken6) = %{version}
Provides:       cmake(Shiboken6Tools) = %{version}
Provides:       pkgconfig(shiboken6) = %{version}

%description devel
Headers, pkg-config, and CMake config files for shiboken6.

%prep
%oreon_sha256
%autosetup -n pyside-setup-everywhere-src-%{version} -p1

%build
%cmake \
  -DBUILD_SHIBOKEN=ON \
  -DBUILD_PYSIDE=OFF \
  -DBUILD_TESTS=ON \
  -DCMAKE_SKIP_INSTALL_RPATH:BOOL=ON \
  -DLIB_SUFFIX=%{pyside_lib_suffix} \
  -DPython_EXECUTABLE=%{__python3} \
  -DFORCE_LIMITED_API=yes
%cmake_build

%install
%cmake_install
%py3_shebang_fix %{buildroot}%{_bindir}/shiboken_tool.py

%check
%ctest

%ldconfig_scriptlets

%files
%license LICENSES/*
%doc README.shiboken6.md README.shiboken6-generator.md
%{_bindir}/shiboken6
%{_bindir}/shiboken_tool.py
%{_libdir}/libshiboken6*.so.*
%{python3_sitearch}/shiboken6/
%{python3_sitearch}/shiboken6_generator/

%files devel
%{_libdir}/libshiboken6*.so
%{_libdir}/cmake/Shiboken6/
%{_libdir}/cmake/Shiboken6Tools/
%{_libdir}/pkgconfig/shiboken6*.pc
%{_includedir}/shiboken6/
%{_prefix}/shiboken6/

%changelog
%autochangelog
