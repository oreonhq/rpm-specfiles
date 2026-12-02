# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash fd5cb783f220ea4526a9afee2f72b582c3e87ef7f91b19bc5c7a6662ffe7fbdc

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check

Name:           kwin
Version:        6.8.3
Release:        1%{?dist}
Summary:        KDE Wayland compositor
License:        GPL-2.0-or-later AND (GPL-2.0-only OR GPL-3.0-only) AND LGPL-2.1-only
URL:            https://invent.kde.org/plasma/kwin
Source0:        https://download.kde.org/stable/plasma/6.8.3/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  breeze-devel
BuildRequires:  kauth-devel
BuildRequires:  kcmutils-devel
BuildRequires:  kconfig-devel
BuildRequires:  kconfigwidgets-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kdeclarative-devel
BuildRequires:  kdecoration-devel
BuildRequires:  kdoctools-devel
BuildRequires:  kglobalaccel-devel
BuildRequires:  kglobalacceld-devel
BuildRequires:  kguiaddons-devel
BuildRequires:  ki18n-devel
BuildRequires:  kidletime-devel
BuildRequires:  kirigami-devel
BuildRequires:  knewstuff-devel
BuildRequires:  knighttime-devel
BuildRequires:  knotifications-devel
BuildRequires:  kpackage-devel
BuildRequires:  kpipewire-devel
BuildRequires:  krunner-devel
BuildRequires:  kscreenlocker-devel
BuildRequires:  kservice-devel
BuildRequires:  ksvg-devel
BuildRequires:  kwayland-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  kxmlgui-devel
BuildRequires:  lcms2-devel
BuildRequires:  libcanberra-devel
BuildRequires:  libcap-devel
BuildRequires:  libdisplay-info-devel
BuildRequires:  libei-devel
BuildRequires:  libplasma-devel
BuildRequires:  libqaccessibilityclient-devel
BuildRequires:  libxcvt-devel
BuildRequires:  milou
BuildRequires:  plasma-activities-devel
BuildRequires:  plasma-wayland-protocols
BuildRequires:  qt6-qt5compat-devel
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtsensors-devel
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  qt6-qtwayland-devel
BuildRequires:  wayland-protocols
BuildRequires:  xcb-util-devel
BuildRequires:  wayland-devel
BuildRequires:  libxkbcommon-devel
BuildRequires:  libX11-devel
BuildRequires:  libxcb-devel
BuildRequires:  xcb-util-cursor-devel
BuildRequires:  xcb-util-wm-devel
BuildRequires:  xcb-util-keysyms-devel
BuildRequires:  xcb-util-image-devel
BuildRequires:  libinput-devel
BuildRequires:  systemd-devel
BuildRequires:  libdrm-devel
BuildRequires:  mesa-libgbm-devel
BuildRequires:  mesa-libEGL-devel
BuildRequires:  libepoxy-devel
BuildRequires:  vulkan-headers
BuildRequires:  vulkan-loader-devel
BuildRequires:  hwdata
BuildRequires:  python3

Requires:       aurorae
Requires:       hwdata
Requires:       milou
Requires:       qt6-qtmultimedia
Requires:       xwayland

%description
The KDE Plasma Wayland compositor.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(KWin) = %{version}
Provides:       cmake(KWinEffects) = %{version}
Provides:       cmake(KWinDBusInterface) = %{version}

%description devel
Headers and CMake config files for kwin.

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
%attr(0755,root,root) %caps(cap_sys_nice=ep) %{_bindir}/kwin_wayland
%{_bindir}/kwin_rules_dialog
%{_bindir}/kwin_wayland_wrapper
%{_libdir}/libkwin.so.*
%{_libdir}/libkwineffects.so.*
%{_libdir}/qt6/plugins/kwin/
%{_libdir}/qt6/plugins/plasma/
%{_qt6_archdatadir}/qml/org/kde/kwin/
%{_datadir}/kwin/
%{_datadir}/applications/
%{_datadir}/icons/
%{_datadir}/qlogging-categories6/
%{_datadir}/wayland-sessions/
%{_datadir}/zsh/
%{_userunitdir}/

%files devel
%{_includedir}/kwin/
%{_includedir}/KWin/
%{_libdir}/libkwin.so
%{_libdir}/libkwineffects.so
%{_libdir}/cmake/KWin/

%changelog
%autochangelog
