# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 0534eae11132405120d11e46bf595bd5dd189bc124ba77a5dd6aae861b48a162

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           aspell
Version:        0.60.8.3
Release:        1%{?dist}
Summary:        Spell checker with support for many languages
License:        LGPL-2.1-only
URL:            http://aspell.net
Source0:        https://ftp.gnu.org/gnu/aspell/aspell-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  gettext-devel
BuildRequires:  perl
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(ncurses)
BuildRequires:  make

%description
GNU Aspell is a spell checker designed to eventually replace Ispell.
It can either be used as a library or as an independent spell checker.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers and unversioned library symlinks for aspell.

%prep
%oreon_sha256
%autosetup -p1
rm m4/lt* m4/libtool.m4
autoreconf -fi

%build
%configure --disable-rpath --disable-static --enable-curses --enable-wide-curses --enable-pspell-compatibility
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
%oreon_autosplit

%ldconfig_scriptlets

%oreon_files
%license COPYING
%doc README

%oreon_files devel

%changelog
%autochangelog
