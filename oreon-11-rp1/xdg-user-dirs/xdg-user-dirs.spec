# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b8e34286278f4fef3e1bfe9685c395ccc0eb50c14d3a2fb4953dd00fbfd3af39
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: xdg-user-dirs
Version: 0.20
Release: 1%{?dist}
Summary: Manage well known user directories
License: GPL-2.0-or-later
URL: https://user-dirs.freedesktop.org
Source0: https://user-dirs.freedesktop.org/releases/xdg-user-dirs-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gettext
BuildRequires: docbook-style-xsl
BuildRequires: libxslt
BuildRequires: pkgconfig(systemd)
%endif

%description
Manage well known user directories like the desktop and documents folders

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
