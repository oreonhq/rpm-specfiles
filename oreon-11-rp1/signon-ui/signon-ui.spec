# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 0906a1adee88e331e9dcf1f2d5978c24f8564fb734f5c114c88bddb63196d3d4
%global gitcommit eef943f0edf3beee8ecb85d4a9dae3656002fc24
%global shortcommit eef943f
%global sourcedate 20231016

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           signon-ui
Version:        0.17^%{sourcedate}git%{shortcommit}
Release:        1%{?dist}
Summary:        Online accounts sign-on UI
License:        GPL-3.0-only
URL:            https://gitlab.com/accounts-sso/signon-ui
Source0:        https://gitlab.com/accounts-sso/signon-ui/-/archive/%{gitcommit}/signon-ui-%{gitcommit}.tar.gz
Patch0:         webengine-cachedir-path.patch
Patch1:         no-fno-rtti.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  qt6-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  libaccounts-qt-devel
BuildRequires:  libnotify-devel
BuildRequires:  libproxy-devel
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qtwebengine-devel
BuildRequires:  signond-devel
BuildRequires:  make

Requires:       qt6-qtwebchannel
Requires:       qt6-qtwebengine

%description
A sign-on UI for the Accounts-SSO and SignOn-SSO frameworks.

%prep
%oreon_sha256
%autosetup -n signon-ui-%{gitcommit} -p1

%build
export PATH="%{_qt6_libexecdir}:%{_qt6_bindir}:$PATH"
%qmake_qt6 PREFIX=%{_prefix}
%make_build

%install
export PATH="%{_qt6_libexecdir}:%{_qt6_bindir}:$PATH"
%make_install INSTALL_ROOT=%{buildroot}

%files
%license COPYING
%doc README
%{_bindir}/signon-ui
%{_datadir}/applications/signon-ui.desktop
%{_datadir}/dbus-1/services/com.canonical.indicators.webcredentials.service
%{_datadir}/dbus-1/services/com.nokia.singlesignonui.service

%changelog
%autochangelog
