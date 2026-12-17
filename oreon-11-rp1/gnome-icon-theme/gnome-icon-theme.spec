# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 359e720b9202d3aba8d477752c4cd11eced368182281d51ffd64c8572b4e503a
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           gnome-icon-theme
Version:        3.12.0
Release:        1%{?dist}
Summary:        GNOME default icons
License:        LGPL-3.0-or-later OR CC-BY-SA-3.0
URL:            https://www.gnome.org
Source0:        https://download.gnome.org/sources/gnome-icon-theme/3.12/gnome-icon-theme-%{version}.tar.xz
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  make
BuildRequires:  intltool
BuildRequires:  hicolor-icon-theme
BuildRequires:  pkgconfig(icon-naming-utils) >= 0.8.7
BuildRequires:  gtk2-devel

Requires:       hicolor-icon-theme

%description
This package contains the default icon theme used by the GNOME desktop.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}

%description devel
The pkg-config file for %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_configure \
    --enable-icon-mapping
%oreon_make

%install
%oreon_make_install
%oreon_autosplit

%oreon_files
%license COPYING COPYING_CCBYSA3 COPYING_LGPL
%doc AUTHORS NEWS README

%oreon_files devel

%changelog
%autochangelog
