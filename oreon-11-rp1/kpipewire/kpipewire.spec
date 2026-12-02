# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6b3175c928322e2084f8c40e51c05c24e3823b05195ff6de7db27c130a19c12f

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check

Name:           kpipewire
Version:        6.8.3
Release:        1%{?dist}
Summary:        Plasma components for PipeWire usage
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/plasma/kpipewire
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavfilter)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(libswscale)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  kcoreaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  libva-devel
BuildRequires:  pipewire-devel
BuildRequires:  plasma-wayland-protocols
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtwayland-devel

%description
KDE components for using PipeWire in Plasma.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pipewire-devel
Provides:       cmake(KPipeWire) = %{version}

%description devel
Headers and CMake config files for kpipewire.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install

%find_lang %{name} --all-name --with-qt

%check
%if %{with check}
export QT_QPA_PLATFORM=offscreen
%ctest
%endif

%ldconfig_scriptlets

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_libdir}/libKPipeWire.so.*
%{_libdir}/libKPipeWireDmaBuf.so.*
%{_libdir}/libKPipeWireRecord.so.*
%{_qt6_archdatadir}/qml/org/kde/pipewire/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KPipeWire/
%{_libdir}/libKPipeWire.so
%{_libdir}/libKPipeWireDmaBuf.so
%{_libdir}/libKPipeWireRecord.so
%{_libdir}/cmake/KPipeWire/

%changelog
%autochangelog
