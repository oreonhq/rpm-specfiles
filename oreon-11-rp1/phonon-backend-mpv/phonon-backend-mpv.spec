# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 8cba7d803c23267bf7431bf79c4a65a03c767c01026a0cced18985bfa418a076

Name: phonon-backend-mpv
Version: 0.1.0
Release: 1%{?dist}
Summary: Phonon multimedia backend using mpv
License: LGPL-2.1-or-later
URL: https://github.com/OpenProgger/phonon-mpv
Source0: https://github.com/OpenProgger/phonon-mpv/archive/refs/tags/v%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: gcc-c++
BuildRequires: extra-cmake-modules
BuildRequires: phonon-devel
BuildRequires: qt6-qtbase-devel
BuildRequires: pkgconfig(mpv)

Requires: mpv-libs%{?_isa}

%description
This Phonon backend plays audio and video through libmpv.

%prep
%oreon_sha256
%autosetup -n phonon-mpv-%{version} -p1

%build
%cmake \
  -DPHONON_BUILD_QT5=OFF \
  -DPHONON_BUILD_QT6=ON
%cmake_build

%install
%cmake_install

%files
%license COPYING.LIB
%{_qt6_plugindir}/phonon4qt6/
%{_datadir}/metainfo/*phonon*mpv*

%changelog
%autochangelog
