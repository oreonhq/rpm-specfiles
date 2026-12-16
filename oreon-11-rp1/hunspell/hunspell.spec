# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9c650ace31d4d8cc1da925a9507c3de1d50f1a54857af2f72429f517d5d53467

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           hunspell
Version:        1.7.6
Release:        1%{?dist}
Summary:        Spell checker and morphological analyzer library
License:        LGPL-2.1-or-later OR GPL-2.0-or-later OR MPL-1.1
URL:            https://hunspell.github.io
Source0:        https://github.com/hunspell/hunspell/releases/download/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  pkgconfig(ncursesw)
BuildRequires:  pkgconfig(readline)
BuildRequires:  make

%description
Hunspell is a spell checker and morphological analyzer designed for
languages with rich morphology and complex word compounding or character
encoding.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(hunspell) = %{version}

%description devel
Headers and the pkg-config file for hunspell.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure \
  --disable-static \
  --with-ui \
  --with-readline
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
pushd %{buildroot}%{_libdir}
ln -s libhunspell-1.7.so libhunspell.so
popd
%oreon_autosplit

%check
%make_build check

%ldconfig_scriptlets

%oreon_files
%license COPYING COPYING.LESSER COPYING.MPL
%doc README.md NEWS AUTHORS

%oreon_files devel

%changelog
%autochangelog
