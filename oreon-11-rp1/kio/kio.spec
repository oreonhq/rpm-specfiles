# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d16d302a3db7a140703082f0a9a7c7127a5bff795c497f2ae7f8cbb53b100b59

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check

Name:           kio
Version:        6.32.0
Release:        1%{?dist}
Summary:        Network transparent access to files and data
License:        LGPL-2.1-only AND LGPL-2.1-or-later AND (LGPL-2.1-only OR LGPL-3.0-only)
URL:            https://invent.kde.org/frameworks/kio
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  libacl-devel
BuildRequires:  karchive-devel
BuildRequires:  kauth-devel
BuildRequires:  kbookmarks-devel
BuildRequires:  kcolorscheme-devel
BuildRequires:  kcompletion-devel
BuildRequires:  kconfig-devel
BuildRequires:  kconfigwidgets-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kded-devel
BuildRequires:  kdoctools-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kitemviews-devel
BuildRequires:  kjobwidgets-devel
BuildRequires:  kservice-devel
BuildRequires:  kwallet-devel
BuildRequires:  kwidgetsaddons-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  libxslt-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  solid-devel

%description
KDE Frameworks library for network-transparent file and data access.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kbookmarks-devel
Requires:       kcompletion-devel
Requires:       kconfig-devel
Requires:       kcoreaddons-devel
Requires:       kitemviews-devel
Requires:       kjobwidgets-devel
Requires:       kservice-devel
Requires:       kwindowsystem-devel
Requires:       solid-devel
Provides:       cmake(KF6KIO) = %{version}

%description devel
Headers and CMake config files for kio.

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
%{_bindir}/ktrash6
%{_bindir}/ktelnetservice6
%{_libexecdir}/kf6/
%{_libdir}/libKF6KIO*.so.6*
%{_libdir}/qt6/plugins/kf6/
%{_datadir}/qlogging-categories6/
%{_datadir}/kf6/
%{_datadir}/kio/
%{_datadir}/kio6/
%{_datadir}/applications/
%{_datadir}/dbus-1/
%{_userunitdir}/
%{_mandir}/man1/
%{_datadir}/knotifications6/
%{_datadir}/polkit-1/
%{_datadir}/templates/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6KIO/

%changelog
%autochangelog
