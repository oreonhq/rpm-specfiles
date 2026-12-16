# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9ca126da9273664dd23a3ccd0c9bebceb7bb534bddd743db31caf6a5a6d4a9e6
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global qt_module qtwebkit
%global upstream_version 5.212.0-alpha4
%global _lto_cflags %{nil}
%global __requires_exclude ^.*_dep.*$

Summary: Qt5 - QtWebKit components
Name:    qt5-%{qt_module}
Version: 5.212.0
Release: 0.1.alpha4%{?dist}

License: LGPL-2.1-only OR GPL-3.0-only WITH Qt-GPL-exception-1.0
Url:     https://github.com/qtwebkit/qtwebkit
Source0: %{url}/releases/download/%{qt_module}-%{upstream_version}/%{qt_module}-%{upstream_version}.tar.xz
Patch0:  0001-Add-ARM-64-support.patch
Patch8:  qtwebkit-5.9.1-armv7-assembly.patch
Patch9:  qtwebkit-5.212-c++17.patch
Patch10: qtwebkit-5.212-ruby-3.2.patch
Patch11: qtwebkit-5.212-libxml-2.12.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: clang-devel
BuildRequires: make
BuildRequires: cmake
BuildRequires: perl
BuildRequires: qt5-qtbase-devel >= 5.15
BuildRequires: qt5-qtbase-private-devel
BuildRequires: qt5-qtdeclarative-devel >= 5.15
BuildRequires: qt5-qtmultimedia-devel >= 5.15
BuildRequires: qt5-qtlocation-devel >= 5.15
BuildRequires: qt5-qtsensors-devel >= 5.15
BuildRequires: qt5-qtwebchannel-devel >= 5.15
BuildRequires: woff2-devel
BuildRequires: sqlite-devel
BuildRequires: gstreamer1-devel
BuildRequires: gstreamer1-plugins-base-devel
BuildRequires: gstreamer1-plugins-bad-free-devel
BuildRequires: bison
BuildRequires: flex
BuildRequires: gperf
BuildRequires: ruby
BuildRequires: ruby-devel
BuildRequires: libXrender-devel
BuildRequires: systemd-devel
BuildRequires: libjpeg-turbo-devel
BuildRequires: fontconfig-devel
BuildRequires: libwebp-devel
BuildRequires: libXcomposite-devel
BuildRequires: libxslt-devel
BuildRequires: libxml2-devel
BuildRequires: libX11-devel
BuildRequires: libXfixes-devel
BuildRequires: libXext-devel
BuildRequires: libICE-devel
BuildRequires: xcb-util-renderutil-devel
BuildRequires: xcb-util-cursor-devel
BuildRequires: xcb-util-image-devel
BuildRequires: xcb-util-keysyms-devel
BuildRequires: xcb-util-devel
BuildRequires: xcb-util-errors-devel
BuildRequires: libicu-devel
BuildRequires: python3
%{?_qt5:Requires: %{_qt5}%{?_isa} = %{_qt5_version}}

%description
Qt WebKit library is an open source web browser engine.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}
Requires: qt5-qtbase-devel%{?_isa}
%description devel
%{summary}.

%prep
%oreon_sha256
%autosetup -p1 -n %{qt_module}-%{upstream_version}

%build
%{qmake_qt5} \
    -spec linux-clang \
%ifarch aarch64 %{arm}
    DEFINES+=ENABLE_JIT=0 DEFINES+=ENABLE_YARR_JIT=0 DEFINES+=ENABLE_ASSEMBLER=0
%endif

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
  'skip:%{_libdir}/libQt5*.prl'

%ldconfig_scriptlets

%oreon_files
%license LICENSE.LGPLv21

%oreon_files devel
%{_qt5_archdatadir}/mkspecs/modules/*.pri
%{_libdir}/libQt5*.prl

%changelog
%autochangelog
