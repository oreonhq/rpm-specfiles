# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash dea89e6bd28e227a69a73bc950f8104ffc4257bbb86709b176973d7acc4a263d

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xkeyboard-config
Version:        2.49
Release:        1%{?dist}
Summary:        X Keyboard Extension configuration data
License:        MIT
URL:            https://www.freedesktop.org/wiki/Software/XKeyboardConfig/
# 2.49 has no x.org release tarball; use the upstream gitlab tag archive
Source0:        https://gitlab.freedesktop.org/%{name}/%{name}/-/archive/%{name}-%{version}/%{name}-%{name}-%{version}.tar.bz2

BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  meson
BuildRequires:  gettext
BuildRequires:  libxslt
BuildRequires:  python3
BuildRequires:  perl-interpreter

Provides:       xkeyboard-config-devel = %{version}-%{release}
Provides:       pkgconfig(xkeyboard-config) = %{version}
Provides:       pkgconfig(xkeyboard-config-2) = %{version}

%description
This package contains X Keyboard Extension (XKB) configuration data
including keymaps, rules, and symbols for many keyboards and layouts.

%prep
%oreon_sha256
%autosetup -n %{name}-%{name}-%{version}

%build
%meson
%meson_build

%install
%meson_install
%find_lang %{name} --with-man --all-name

%check
%meson_test

%files -f %{name}.lang
%license COPYING
%doc README.md
%{_datadir}/X11/xkb
%{_datadir}/xkeyboard-config-2/
%{_datadir}/pkgconfig/xkeyboard-config.pc
%{_datadir}/pkgconfig/xkeyboard-config-2.pc
%{_mandir}/man7/xkeyboard-config.7*
%{_mandir}/man7/xkeyboard-config-2.7*

%changelog
%autochangelog
