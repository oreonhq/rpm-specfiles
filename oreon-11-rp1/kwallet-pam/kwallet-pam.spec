# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash c72d451babc36b0b784ba8e2bad02dd52e416f21a89b7372444ec28afc772ea7

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           kwallet-pam
Version:        6.8.3
Release:        1%{?dist}
Summary:        KWallet PAM integration
License:        LGPL-2.1-or-later
URL:            https://invent.kde.org/plasma/kwallet-pam
Source0:        https://download.kde.org/stable/plasma/%{version}/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  gcc
BuildRequires:  extra-cmake-modules
BuildRequires:  libgcrypt-devel
BuildRequires:  pam-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  kwallet-devel

Requires:       kwallet
Requires:       socat

%description
PAM module to automatically unlock KWallet using the login password.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake
%cmake_build

%install
%cmake_install

%files
%license LICENSES/*
%{_libdir}/security/pam_kwallet5.so
%{_libdir}/libexec/pam_kwallet_init
%{_sysconfdir}/xdg/autostart/pam_kwallet_init.desktop
%{_userunitdir}/plasma-kwallet-pam.service

%changelog
%autochangelog
