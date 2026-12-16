# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash be13ec1de1b9362a1112913871f390abb0bc85a61ff239eea3929264ace10ad8
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global qt_module qtremoteobjects

%if 0%{?unstable}
%global prerelease rc
%endif

%global examples 1

Summary: Qt6 - Qt Remote Objects
Name:    qt6-%{qt_module}
Version: 6.12.1
Release: %{autorelease}

License: LGPL-3.0-only OR GPL-3.0-only WITH Qt-GPL-exception-1.0
Url:     http://www.qt.io
%global  majmin %(echo %{version} | cut -d. -f1-2)
%global  qt_version %(echo %{version} | cut -d~ -f1)

%if 0%{?unstable}
Source0: https://download.qt.io/development_releases/qt/%{majmin}/%{qt_version}/submodules/%{qt_module}-everywhere-src-%{qt_version}-%{prerelease}.tar.xz
%else
Source0: https://download.qt.io/official_releases/qt/%{majmin}/%{version}/submodules/%{qt_module}-everywhere-src-%{version}.tar.xz
%endif

BuildRequires: oreon-rpm-macros
BuildRequires: cmake
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires: gcc
BuildRequires: ninja-build
BuildRequires: qt6-rpm-macros
BuildRequires: qt6-qtbase-private-devel >= %{version}
BuildRequires: qt6-qtbase-devel
%{?_qt6:Requires: %{_qt6}%{?_isa} = %{_qt6_version}}
BuildRequires: qt6-qtdeclarative-devel
BuildRequires: pkgconfig(xkbcommon) >= 0.5.0

%description
Qt Remote Objects (QtRO) is an inter-process communication (IPC) module developed for Qt.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: qt6-qtbase-devel%{?_isa}
%description devel
%{summary}.

%if 0%{?examples}
%package examples
Summary: Programming examples for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description examples
%{summary}.
%endif

%prep
%oreon_sha256
%autosetup -n %{qt_module}-everywhere-src-%{qt_version}%{?unstable:-%{prerelease}} -p1

%build
%cmake_qt6 \
  -DQT_BUILD_EXAMPLES:BOOL=%{?examples:ON}%{!?examples:OFF} \
  -DQT_INSTALL_EXAMPLES_SOURCES=%{?examples:ON}%{!?examples:OFF}

%cmake_build

%install
%cmake_install
rm -rf %{buildroot}%{_prefix}/tests
%oreon_autosplit %{?examples:examples:%{_qt6_examplesdir}}
main=%{_builddir}/%{name}.files
devel=%{_builddir}/%{name}-devel.files
grep -E '/metatypes/|/modules/|/mkspecs/|\.prl$' "$main" >> "$devel" || true
grep -Ev '/metatypes/|/modules/|/mkspecs/|\.prl$' "$main" > "$main.new"
mv "$main.new" "$main"

%ldconfig_scriptlets

%oreon_files
%license LICENSES/*

%oreon_files devel

%if 0%{?examples}
%oreon_files examples
%endif

%changelog
%autochangelog
