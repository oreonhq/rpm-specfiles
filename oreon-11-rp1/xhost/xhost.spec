# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: MIT

%global source0_hash a8afd70059479c712948b895e41c35a4a8bfcede3ba2d5a4b855c88bbb725be1

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           xhost
Version:        1.0.10
Release:        1%{?dist}
Summary:        Server access control program for X
License:        MIT
URL:            https://xorg.freedesktop.org
Source0:        https://www.x.org/pub/individual/app/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  make
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  gettext
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xau)
BuildRequires:  pkgconfig(xmu)
BuildRequires:  pkgconfig(xorg-macros) >= 1.8
BuildRequires:  pkgconfig(xtrans)

%description
The xhost program is used to add and delete host names or user names to the
list allowed to make connections to the X server.

%prep
%oreon_sha256
%autosetup -p1

%build
autoreconf -vfi
%configure --disable-silent-rules
%make_build

%install
%make_install
%oreon_filelist

%oreon_files
%license COPYING

%changelog
%autochangelog
