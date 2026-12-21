# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b1378679df4485b4459f609a3304238b3e92d91e43744c47b70abbe690d883d5
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           icon-naming-utils
Version:        0.8.90
Release:        1%{?dist}
Summary:        Icon handling tools of the Tango Project
License:        GPL-2.0-or-later
URL:            https://tango.freedesktop.org/Standard_Icon_Naming_Specification
Source0:        https://tango.freedesktop.org/releases/%{name}-%{version}.tar.bz2
Patch0:         icon-naming-utils-0.8.7-paths.patch
Patch1:         icon-naming-utils-0.8.90-xfce.patch
Patch2:         03_gtk_apply_close_ok.patch
Patch3:         04_add_gtk_stock_directory.patch
Patch4:         icon-naming-utils-0.8.6-missinglink.patch
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  perl(XML::Simple)

%description
This utility maps the icon names used by the GNOME and KDE desktops to the icon
names proposed in the Icon Naming Specification.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}-%{release}

%description devel
The pkg-config file for %{name}.

%prep
%oreon_sha256
%autosetup -p1
autoreconf

%build
%oreon_configure \
    --prefix=%{_prefix} \
    --libdir=%{_prefix}/lib \
    --libexecdir=%{_prefix}/lib
%oreon_make

%install
%oreon_make_install
%oreon_autosplit

%oreon_files
%doc AUTHORS ChangeLog

%oreon_files devel

%changelog
%autochangelog
