# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 20a40732228cf0734c5b2335d4a816c1cab97dcdcc6d13073c0b1065e1c6c608
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap


%global qt_module qtimageformats

%global examples 1

Summary: Qt6 plugins for additional image formats
Name:    qt6-%{qt_module}
Version: 6.12.1
Release: 1%{?dist}

License: LGPL-3.0-only OR GPL-3.0-only WITH Qt-GPL-exception-1.0
Url:     http://www.qt.io
%global majmin %(echo %{version} | cut -d. -f1-2)
%global  qt_version %(echo %{version} | cut -d~ -f1)

Source0: https://download.qt.io/official_releases/qt/%{majmin}/%{version}/submodules/%{qt_module}-everywhere-src-%{version}.tar.xz

%global __provides_exclude_from ^%{_qt6_plugindir}/.*\\.so$

BuildRequires: oreon-rpm-macros
BuildRequires: qt6-rpm-macros
BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: qt6-qtbase-private-devel >= %{version}
BuildRequires: qt6-qtbase-devel
BuildRequires: pkgconfig(libtiff-4)
BuildRequires: pkgconfig(libwebp)
BuildRequires: pkgconfig(libmng)
BuildRequires: pkgconfig(jasper)
BuildRequires: pkgconfig(libjpeg)
%{?_qt6:Requires: %{_qt6}%{?_isa} = %{_qt6_version}}

%description
Plugins that add support for extra image formats to Qt 6, including
TIFF, WebP, MNG, JPEG 2000, TGA, ICNS, WBMP and DDS.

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
%autosetup -n %{qt_module}-everywhere-src-%{qt_version} -p1

%build
%cmake_qt6 \
  -DQT_FEATURE_jasper=ON \
  -DQT_BUILD_EXAMPLES:BOOL=%{?examples:ON}%{!?examples:OFF} \
  -DQT_INSTALL_EXAMPLES_SOURCES=%{?examples:ON}%{!?examples:OFF}
%cmake_build

%install
%cmake_install
%oreon_autosplit %{?examples:examples:%{_qt6_examplesdir}}
main=%{_builddir}/%{name}.files
devel=%{_builddir}/%{name}-devel.files
grep -E '/metatypes/|/modules/|/mkspecs/|\.prl$' "$main" >> "$devel" || true
grep -Ev '/metatypes/|/modules/|/mkspecs/|\.prl$' "$main" > "$main.new"
mv "$main.new" "$main"

%oreon_files
%license LICENSES/GPL* LICENSES/LGPL*

%oreon_files devel

%if 0%{?examples}
%oreon_files examples
%endif

%changelog
%autochangelog
