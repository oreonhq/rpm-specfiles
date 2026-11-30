# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 124b01267acf603c3afd9fb9599a33fee7a28d65756890163e9593a3932084dd

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kirigami-addons
Version:        1.16.1
Release:        1%{?dist}
Summary:        Add-ons for the Kirigami framework
License:        LGPL-2.0-or-later AND GPL-2.0-or-later
URL:            https://invent.kde.org/libraries/kirigami-addons
Source0:        https://download.kde.org/stable/kirigami-addons/kirigami-addons-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  kcolorscheme-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kcrash-devel
BuildRequires:  kglobalaccel-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kiconthemes-devel
BuildRequires:  kirigami-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  qt6-qtmultimedia-devel

%description
Additional visual and functional components for applications that use Kirigami.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kirigami-devel
Provides:       cmake(KFKirigamiAddons) = %{version}

%description devel
Headers and CMake config files for kirigami-addons.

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
export QT_QPA_PLATFORM=offscreen
%ctest

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_qt6_archdatadir}/qml/org/kde/kirigamiaddons/
%{_qt6_archdatadir}/qml/org/kde/kirigamiaddonsformcard/
%{_qt6_archdatadir}/qml/org/kde/kirigamiaddonssettings/
%{_qt6_archdatadir}/qml/org/kde/kirigamiaddonsstatefulapp/
%{_qt6_archdatadir}/qml/org/kde/kirigamiaddonstreeview/
%{_qt6_archdatadir}/qml/org/kde/kirigamiaddonsdelegates/
%{_qt6_archdatadir}/qml/org/kde/kirigamiaddonscomponents/
%{_qt6_archdatadir}/qml/org/kde/kirigamiaddonsdateandtime/
%{_qt6_archdatadir}/qml/org/kde/kirigamiaddonslabs/
%{_datadir}/qlogging-categories6/

%files devel
%{_includedir}/KirigamiAddons/
%{_includedir}/kirigami-addons/
%{_libdir}/cmake/KFKirigamiAddons/

%changelog
%autochangelog
