# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e69260e45e0aca2f9503a051833a390dc705fd71520a7f6e147c53418da2e690
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global qt_module qtspeech
%global commit a384f0d4fb8a2d0743d5dfdf12e40f6d76f8714c

Summary: Qt5 - TextToSpeech component
Name:    qt5-%{qt_module}
Version: 5.15.18
Release: 1%{?dist}

License: LGPL-3.0-only OR GPL-3.0-only WITH Qt-GPL-exception-1.0
Url:     https://www.qt.io
Source0: https://invent.kde.org/qt/qt/%{qt_module}/-/archive/%{commit}/%{qt_module}-%{commit}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: make
BuildRequires: qt5-qtbase-devel >= %{version}
BuildRequires: qt5-qtbase-private-devel
BuildRequires: speech-dispatcher-devel
%{?_qt5:Requires: %{_qt5}%{?_isa} = %{_qt5_version}}

%description
The Qt Speech module provides text to speech support.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: qt5-qtbase-devel%{?_isa}
%description devel
%{summary}.

%package examples
Summary: Programming examples for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
%description examples
%{summary}.

%prep
%oreon_sha256
%autosetup -n %{qt_module}-%{commit}
mkdir .git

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
