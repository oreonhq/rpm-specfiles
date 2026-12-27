# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1749b71f2df795ed4823ff42bb1c46bc98a67d82db6450030736e5a404d75c47
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libwacom
Version:        2.20.1
Release:        1%{?dist}
Summary:        Tablet Information Client Library
Requires:       %{name}-data

License:        HPND
URL:            https://github.com/linuxwacom/libwacom

Source0:        https://github.com/linuxwacom/libwacom/releases/download/%{name}-%{version}/%{name}-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc
BuildRequires:  meson
BuildRequires:  glib2-devel
BuildRequires:  libgudev1-devel
BuildRequires:  libevdev-devel
BuildRequires:  systemd
BuildRequires:  systemd-devel
BuildRequires:  git-core
BuildRequires:  libxml2-devel
BuildRequires:  python3-pytest
BuildRequires:  python3-libevdev
BuildRequires:  python3-pyudev

Requires:       %{name}-data = %{version}-%{release}

%description
%{name} is a library that provides information about Wacom tablets and
tools. This information can then be used by drivers or applications to tweak
the UI or general settings to match the physical tablet.

%package devel
Summary:        Tablet Information Client Library Development Package
Requires:       %{name} = %{version}-%{release}
Requires:       pkgconfig

%description devel
Tablet information client library development package.

%package data
Summary:        Tablet Information Client Library Data Files
BuildArch:      noarch

%description data
Tablet information client library data files.

%package utils
Summary:        Tablet Information Client Library Utilities Package
Requires:       %{name} = %{version}-%{release}
Requires:       python3-libevdev python3-pyudev

%description utils
Utilities to handle and/or debug libwacom devices.

%prep
%oreon_sha256
%autosetup -S git

%build
%meson -Dtests=enabled -Ddocumentation=disabled
%meson_build

%install
%meson_install
install -d ${RPM_BUILD_ROOT}/%{_udevrulesdir}
%oreon_autosplit \
  opt:data:%{_udevrulesdir}/65-libwacom.rules \
  opt:data:%{_udevhwdbdir}/65-libwacom.hwdb \
  opt:data:%{_datadir}/libwacom/*.tablet \
  opt:data:%{_datadir}/libwacom/*.stylus \
  opt:data:%{_datadir}/libwacom/layouts/*.svg \
  opt:utils:%{_bindir}/libwacom-list-devices \
  opt:utils:%{_bindir}/libwacom-show-stylus \
  opt:utils:%{_mandir}/man1/libwacom-list-devices.1* \
  opt:utils:%{_mandir}/man1/libwacom-show-stylus.1*

%check
%meson_test

%ldconfig_scriptlets

%oreon_files
%license COPYING
%doc README.md

%oreon_files devel

%oreon_files data
%doc COPYING

%oreon_files utils

%changelog
%autochangelog
