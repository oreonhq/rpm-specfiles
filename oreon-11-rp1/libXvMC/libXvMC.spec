# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e4be9eb6b6bafdbbf81f47f7163047215376e45e2dc786d0ea6181c930725ed9

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libXvMC
Version:        1.0.14
Release:        1%{?dist}
Summary:        X.Org X11 libXvMC runtime library
License:        MIT
URL:            https://www.x.org
Source0:        https://www.x.org/archive/individual/lib/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  pkgconf
BuildRequires:  xorgproto
BuildRequires:  libX11-devel
BuildRequires:  libXext-devel
BuildRequires:  libXv-devel

%description
X.Org X11 libXvMC runtime library.

%package devel
Summary:        X.Org X11 libXvMC development package
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
X.Org X11 libXvMC development package.

%prep
%oreon_sha256
%autosetup -p1

%build
%meson
%meson_build

%install
%meson_install
rm -f %{buildroot}%{_includedir}/X11/extensions/vldXvMC.h
%oreon_autosplit

%oreon_files
%license COPYING

%oreon_files devel

%changelog
%autochangelog
