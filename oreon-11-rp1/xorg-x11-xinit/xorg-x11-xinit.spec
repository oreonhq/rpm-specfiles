# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 40a47c7a164c7f981ce3787b4b37f7e411fb43231dcde543d70094075dacfef9

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xorg-x11-xinit
Version:        1.4.4
Release:        1%{?dist}
Summary:        X.Org X11 X Window System xinit startup scripts
License:        MIT
URL:            https://www.x.org
Source0:        https://www.x.org/archive/individual/app/xinit-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconf
BuildRequires:  xorg-x11-util-macros
BuildRequires:  libX11-devel

Provides:       xinit = %{version}-%{release}
Requires:       xorg-x11-xauth
Requires:       coreutils

%description
X.Org X11 X Window System xinit startup scripts.

%prep
%oreon_sha256
%autosetup -p1 -n xinit-%{version}

%build
%configure --with-xinitdir=%{_sysconfdir}/X11/xinit
%make_build

%install
%make_install
%oreon_filelist

%oreon_files
%license COPYING

%changelog
%autochangelog
