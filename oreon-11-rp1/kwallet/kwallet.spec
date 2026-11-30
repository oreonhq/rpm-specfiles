# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d68f74617519d1ebc88f152c29d51333f600b9f0aa8757c0a4fe49a40a5107fa

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kwallet
Version:        6.32.0
Release:        1%{?dist}
Summary:        Safe desktop-wide storage for passwords
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/frameworks/kwallet
Source0:        https://download.kde.org/stable/frameworks/6.32/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  gettext
BuildRequires:  gpgmepp-devel
BuildRequires:  kcolorscheme-devel
BuildRequires:  kconfig-devel
BuildRequires:  kcoreaddons-devel
BuildRequires:  kcrash-devel
BuildRequires:  kdbusaddons-devel
BuildRequires:  kdoctools-devel
BuildRequires:  ki18n-devel
BuildRequires:  knotifications-devel
BuildRequires:  kservice-devel
BuildRequires:  kwidgetsaddons-devel
BuildRequires:  kwindowsystem-devel
BuildRequires:  libgcrypt-devel
BuildRequires:  libsecret-devel
BuildRequires:  qca-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel

%description
KDE Frameworks library and daemon for storing passwords and secrets.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kconfig-devel
Provides:       cmake(KF6Wallet) = %{version}

%description devel
Headers and CMake config files for kwallet.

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

%ldconfig_scriptlets

%files -f %{name}.lang
%license LICENSES/*
%doc README.md
%{_bindir}/kwallet-query
%{_libexecdir}/kf6/kwalletd6
%{_libexecdir}/kf6/ksecretd
%{_libdir}/libKF6Wallet.so.6*
%{_libdir}/libKF6WalletBackend.so.6*
%{_datadir}/qlogging-categories6/
%{_datadir}/dbus-1/
%{_userunitdir}/
%{_datadir}/xdg-desktop-portal/
%{_datadir}/applications/

%files devel
%{_includedir}/KF6/
%{_libdir}/libKF6*.so
%{_libdir}/cmake/KF6Wallet/

%changelog
%autochangelog
