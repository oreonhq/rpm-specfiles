# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 32ba7a637f05ae2e198b215a814a3945b6b9ddd3b5fafff2406436994ccc0843
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global qt_module qtquick3d

%if 0%{?unstable}
%global prerelease rc
%endif

%global examples 1

%global system_assimp 1
%global system_openxr 1

Summary: Qt6 - Quick3D Libraries and utilities
Name:    qt6-%{qt_module}
Version: 6.12.1
Release: 1%{?dist}

License: LGPL-3.0-only OR GPL-3.0-only WITH Qt-GPL-exception-1.0
Url:     http://www.qt.io
%global majmin %(echo %{version} | cut -d. -f1-2)
%global  qt_version %(echo %{version} | cut -d~ -f1)

%if 0%{?unstable}
Source0: https://download.qt.io/development_releases/qt/%{majmin}/%{qt_version}/submodules/%{qt_module}-everywhere-src-%{qt_version}-%{prerelease}.tar.xz
%else
Source0: https://download.qt.io/official_releases/qt/%{majmin}/%{version}/submodules/%{qt_module}-everywhere-src-%{version}.tar.xz
%endif
Patch0:  qtquick3d-fix-build-with-gcc11.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: qt6-rpm-macros >= %{version}
BuildRequires: qt6-qtbase-static >= %{version}
BuildRequires: qt6-qtbase-private-devel
%{?_qt6:Requires: %{_qt6}%{?_isa} = %{_qt6_version}}
BuildRequires: qt6-qtdeclarative-devel
BuildRequires: qt6-qtdeclarative-static
BuildRequires: qt6-qtquicktimeline-devel
BuildRequires: qt6-qtshadertools-devel
%if 0%{?system_assimp}
BuildRequires: pkgconfig(assimp) >= 5.0.0
%else
Provides:      bundled(assimp)
%endif
%if 0%{?system_openxr}
BuildRequires: openxr-devel
%else
Provides:      bundled(openxr)
%endif

%ifarch aarch64 x86_64
Provides:      bundled(embree3) = 3.13.3
%endif

%description
The Qt 6 Quick3D library.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: qt6-qtbase-devel%{?_isa}
Requires: qt6-qtdeclarative-devel%{?_isa}
Provides: cmake(Qt6Quick3D) = %{version}
Provides: cmake(Qt6Quick3DRuntimeRender) = %{version}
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

%define _lto_cflags %{nil}

%cmake_qt6 \
  -DQT_BUILD_EXAMPLES:BOOL=%{?examples:ON}%{!?examples:OFF} \
  -DQT_INSTALL_EXAMPLES_SOURCES=%{?examples:ON}%{!?examples:OFF} \
  -DFEATURE_system_assimp=%{?system_assimp:ON}%{!?system_assimp:OFF} \
  -DFEATURE_system_openxr=%{?system_openxr:ON}%{!?system_openxr:OFF}

%cmake_build

%install
%cmake_install
rm -rf %{buildroot}%{_prefix}/tests

mkdir -p %{buildroot}%{_bindir}
pushd %{buildroot}%{_qt6_bindir}
for i in * ; do
  case "${i}" in
    balsam|meshdebug|shadergen|balsamui|instancer|materialeditor|shapegen|lightmapviewer|particleshadergen)
      ln -v  ${i} %{buildroot}%{_bindir}/${i}-qt6
      ;;
    *)
      ln -v  ${i} %{buildroot}%{_bindir}/${i}
      ;;
  esac
done
popd

pushd %{buildroot}%{_qt6_libdir}
for prl_file in libQt6*.prl ; do
  sed -i -e "/^QMAKE_PRL_BUILD_DIR/d" ${prl_file}
  if [ -f "$(basename ${prl_file} .prl).so" ]; then
    rm -fv "$(basename ${prl_file} .prl).la"
    sed -i -e "/^QMAKE_PRL_LIBS/d" ${prl_file}
  fi
done
popd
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
