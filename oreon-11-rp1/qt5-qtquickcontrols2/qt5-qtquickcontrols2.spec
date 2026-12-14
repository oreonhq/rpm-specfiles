# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3dfc92cb64fb330ff4538bec7f5c34906289728d53b046f478f05787ddc00db9
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global qt_module qtquickcontrols2

Summary: Qt5 - QtQuickControls2 components
Name:    qt5-%{qt_module}
Version: 5.15.18
Release: 1%{?dist}

License: LGPL-3.0-only OR GPL-3.0-only WITH Qt-GPL-exception-1.0 OR GFDL-1.3-only
Url:     http://www.qt.io
%global majmin 5.15
Source0: https://download.qt.io/archive/qt/%{majmin}/%{version}/submodules/%{qt_module}-everywhere-opensource-src-%{version}.tar.xz

Patch0:  qtquickcontrols2-beta3-compile.patch
# From https://invent.kde.org/qt/qt/qtquickcontrols2 -b kde/5.15
Patch1001: 0001-Unset-mouseGrabberPopup-if-it-s-removed-from-childre.patch
Patch1002: 0002-Ensure-we-don-t-crash-when-changing-sizes-after-clea.patch
Patch1003: 0003-implement-a11y-pressing-of-qquickabstractbutton.patch
Patch1004: 0004-Fix-the-popup-position-of-a-Menu.patch
Patch1005: 0005-Accessibility-respect-value-in-attached-Accessible-i.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: make
BuildRequires: cmake >= 3.11.0
BuildRequires: qt5-qtbase-devel >= %{version}
BuildRequires: qt5-qtbase-private-devel
BuildRequires: qt5-qtdeclarative-devel >= %{version}
# symbol mismatches when internal APIs or ABIs changed
BuildConflicts: %{name}
BuildConflicts: %{name}-devel
%{?_qt5:Requires: %{_qt5}%{?_isa} = %{_qt5_version}}

%description
Qt Quick Controls.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: qt5-qtbase-devel%{?_isa}
Requires: qt5-qtdeclarative-devel%{?_isa}
%description devel
%{summary}.

%package examples
Summary: Programming examples for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description examples
%{summary}.

%prep
%oreon_sha256
%autosetup -n %{qt_module}-everywhere-src-%{version} -p1
%{_qt5_bindir}/syncqt.pl -version %{version}

%build
%{qmake_qt5}
%make_build

%install
make install INSTALL_ROOT=%{buildroot}

pushd %{buildroot}%{_qt5_libdir}
for prl_file in libQt5*.prl ; do
  sed -i -e "/^QMAKE_PRL_BUILD_DIR/d" ${prl_file}
  if [ -f "$(basename ${prl_file} .prl).so" ]; then
    rm -fv "$(basename ${prl_file} .prl).la"
    sed -i -e "/^QMAKE_PRL_LIBS/d" ${prl_file}
  fi
done
popd

%oreon_autosplit \
  'skip:%{_qt5_archdatadir}/mkspecs/modules/*' \
  'skip:%{_libdir}/libQt5*.prl' \
  'examples:%{_qt5_examplesdir}'

%ldconfig_scriptlets

%oreon_files
%license LICENSE.*

%oreon_files devel
%{_qt5_archdatadir}/mkspecs/modules/*.pri
%{_libdir}/libQt5*.prl

%oreon_files examples

%changelog
%autochangelog
