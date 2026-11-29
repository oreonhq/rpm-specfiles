# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ec50534d7749be0e1503c5504f826c61d1460d2b41cb84518fa6b2f5547d1e1e
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gnome-backgrounds
Version: 51.0.1
Release: 1%{?dist}
Summary: GNOME Backgrounds
License: LicenseRef-Unknown
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/gnome-backgrounds/51/gnome-backgrounds-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
%endif

%description
GNOME Backgrounds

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
%license COPYING
