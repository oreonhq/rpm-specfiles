# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash dd2a762697c463148a8f59867089a5ebf2dd1449d869f93764b76c12bcf8acc0

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           enchant
Version:        2.8.21
Release:        1%{?dist}
Summary:        Generic spell-checking library
License:        LGPL-2.1-or-later
URL:            https://rrthomas.github.io/enchant/
Source0:        https://github.com/rrthomas/enchant/releases/download/v%{version}/enchant-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  aspell-devel
BuildRequires:  pkgconfig(hunspell)
BuildRequires:  pkgconfig(nuspell)
BuildRequires:  pkgconfig(UnitTest++)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  vala
BuildRequires:  groff
BuildRequires:  doxygen
BuildRequires:  aspell-en
BuildRequires:  make

%description
Enchant is a library (and command-line program) that wraps a number of
different spelling libraries and programs with a consistent interface.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       pkgconfig(enchant-2) = %{version}

%description devel
Headers and the pkg-config file for enchant.

%prep
%oreon_sha256
%autosetup -p1

%build
%configure \
  --disable-static \
  --enable-relocatable \
  --with-aspell \
  --with-hunspell \
  --with-nuspell
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
%oreon_autosplit
grep -E "/vala/vapi/" %{_builddir}/%{name}.files >> %{_builddir}/%{name}-devel.files || true
grep -Ev "/vala/vapi/" %{_builddir}/%{name}.files > %{_builddir}/%{name}.files.new
mv %{_builddir}/%{name}.files.new %{_builddir}/%{name}.files

%check
%make_build check

%ldconfig_scriptlets

%oreon_files
%license COPYING.LIB
%doc README.md AUTHORS NEWS

%oreon_files devel

%changelog
%autochangelog
