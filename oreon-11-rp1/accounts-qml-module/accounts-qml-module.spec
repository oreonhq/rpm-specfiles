# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global commit 05e79ebbbf3784a87f72b7be571070125c10dfe3
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global source0_hash 1a53a6d8a3a56694244bc24bdab844d91420483744822d08ae8517ff7df84763

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           accounts-qml-module
Version:        0.7^20231028git%{shortcommit}
Release:        1%{?dist}
Summary:        QML bindings for signond and libaccounts-qt
License:        LGPL-2.1-only
URL:            https://gitlab.com/accounts-sso/accounts-qml-module
Source0:        https://gitlab.com/accounts-sso/accounts-qml-module/-/archive/%{commit}/accounts-qml-module-%{commit}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  qt6-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel
BuildRequires:  qt6-qttools-devel
BuildRequires:  libaccounts-qt-devel
BuildRequires:  signond-devel
BuildRequires:  make

%description
QML bindings for the Accounts-SSO and SignOn-SSO stack.

%prep
%oreon_sha256
%autosetup -n accounts-qml-module-%{commit} -p1

%build
%qmake_qt6 PREFIX=%{_prefix} LIBDIR=%{_libdir}
%make_build

%install
export QT_QPA_PLATFORM=offscreen
%make_install INSTALL_ROOT=%{buildroot}
rm -f %{buildroot}%{_bindir}/tst_plugin

%files
%license COPYING
%doc README.md
%{_qt6_archdatadir}/qml/SSO/OnlineAccounts/
%{_datadir}/accounts-qml-module/

%changelog
%autochangelog
