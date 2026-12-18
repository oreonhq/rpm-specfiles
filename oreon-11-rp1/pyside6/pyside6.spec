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

Name:           pyside6
Version:        6.12.1
Release:        1%{?dist}
Summary:        Python bindings for Qt 6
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
BuildRequires:  cmake(Shiboken6)
BuildRequires:  cmake(Shiboken6Tools)
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Sql)
BuildRequires:  cmake(Qt6Xml)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6OpenGL)
BuildRequires:  cmake(Qt6OpenGLWidgets)
BuildRequires:  cmake(Qt6PrintSupport)
BuildRequires:  cmake(Qt6Test)
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6QuickWidgets)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  cmake(Qt6SvgWidgets)
BuildRequires:  cmake(Qt6Designer)
BuildRequires:  cmake(Qt6Help)
BuildRequires:  cmake(Qt6UiTools)
BuildRequires:  cmake(Qt6Multimedia)
BuildRequires:  cmake(Qt6MultimediaWidgets)
BuildRequires:  cmake(Qt6Positioning)
BuildRequires:  cmake(Qt6Location)
BuildRequires:  cmake(Qt6Sensors)
BuildRequires:  cmake(Qt6SerialPort)
BuildRequires:  cmake(Qt6WebChannel)
BuildRequires:  cmake(Qt6WebSockets)
BuildRequires:  cmake(Qt6TextToSpeech)
BuildRequires:  cmake(Qt6RemoteObjects)
BuildRequires:  cmake(Qt6Quick3D)
BuildRequires:  cmake(Qt6Bluetooth)
BuildRequires:  cmake(Qt6Nfc)
Requires:       shiboken6%{?_isa} = %{version}

%description
PySide6 provides Python bindings for the Qt 6 application framework.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       shiboken6-devel%{?_isa} = %{version}-%{release}
Requires:       python3-devel
Provides:       cmake(PySide6) = %{version}
Provides:       pkgconfig(pyside6) = %{version}

%description devel
Headers, typesystem files, pkg-config, and CMake config for PySide6.

%prep
%oreon_sha256
%autosetup -n pyside-setup-everywhere-src-%{version} -p1

%build
%cmake \
  -DBUILD_SHIBOKEN=OFF \
  -DBUILD_PYSIDE=ON \
  -DBUILD_TESTS=ON \
  -DNO_QT_TOOLS=yes \
  -DCMAKE_SKIP_INSTALL_RPATH:BOOL=ON \
  -DLIB_SUFFIX=%{pyside_lib_suffix} \
  -DPython_EXECUTABLE=%{__python3} \
  -DFORCE_LIMITED_API=yes
%cmake_build

%install
%cmake_install
%py3_shebang_fix %{buildroot}%{_bindir}/pyside_tool.py %{buildroot}%{_bindir}/qtpy2cpp_lib/tests/baseline/basic_test.py
%oreon_autosplit

%check
export QT_QPA_PLATFORM=offscreen
%ctest

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*
%doc README.pyside6.md

%oreon_files devel

%changelog
%autochangelog
