# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6a18db76dd2bcc3de7d9a9379c025295817264baa1f2ed8caaac7da44e04e931

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           pulseaudio-qt
Version:        1.7.0
Release:        1%{?dist}
Summary:        PulseAudio Qt bindings
License:        LGPL-2.1-only OR LGPL-3.0-only
URL:            https://invent.kde.org/libraries/pulseaudio-qt
Source0:        https://download.kde.org/stable/pulseaudio-qt/pulseaudio-qt-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  pulseaudio-libs-devel
BuildRequires:  qt6-qtdeclarative-devel

%description
Qt bindings for PulseAudio used by Plasma and KDE applications.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(PulseAudioQt) = %{version}

%description devel
Headers and CMake config files for pulseaudio-qt.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON \
  -DBUILD_WITH_QT6=ON
%cmake_build

%install
%cmake_install

%check
export QT_QPA_PLATFORM=offscreen
%ctest

%ldconfig_scriptlets

%files
%license LICENSES/*
%doc README.md
%{_libdir}/libPulseAudioQt.so.*

%files devel
%{_includedir}/PulseAudioQt/
%{_libdir}/libPulseAudioQt.so
%{_libdir}/cmake/PulseAudioQt/

%changelog
%autochangelog
