# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4142563951a5897cdc42db080d50edea2e7decf2d85da1d1e7fba2b02ec9f455
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-app-list
Version: 2026.08
Release: 1%{?dist}
Summary: List of GNOME applications for the software center
License: LGPL-2.1-or-later
URL: https://gitlab.gnome.org/GNOME/gnome-app-list
Source0: https://download.gnome.org/sources/gnome-app-list/2026/gnome-app-list-%{version}.tar.xz
BuildArch: noarch

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gettext
%endif

%description
This package contains the curated list of GNOME applications used by GNOME
Software to feature applications.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson
%oreon_meson_build

%install
%oreon_meson_install
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license LICENSES/LGPL-2.1-or-later.txt
