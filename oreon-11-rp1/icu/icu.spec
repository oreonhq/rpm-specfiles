# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 195b1dbb083321cc097e8cf88eca73de34fb41418f091748f7b6a829a4d40f1d

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: icu
Version: 79.1
Release: 1%{?dist}
Summary: International Components for Unicode tools
License: Unicode-DFS-2016 AND BSD-2-Clause AND BSD-3-Clause AND NAIST-2003
URL: https://icu.unicode.org/
Source0: https://github.com/unicode-org/icu/archive/refs/tags/release-%{version}.tar.gz#/icu-release-%{version}.tar.gz
Source1: metaZones.txt
Source2: timezoneTypes.txt
Source3: windowsZones.txt
Source4: zoneinfo64.txt
Source10: icu-config.sh
Patch4: gennorm2-man.patch
Patch5: icuinfo-man.patch
Patch6: 3496.patch

BuildRequires: oreon-rpm-macros
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: doxygen
BuildRequires: graphviz
BuildRequires: web-assets
BuildRequires: spdlog
BuildRequires: xapian-core
BuildRequires: autoconf
BuildRequires: python3
BuildRequires: make

Requires: libicu%{?_isa} = %{version}-%{release}

%description
ICU tools for Unicode and globalization support.

%package -n libicu
Summary: ICU shared libraries

%description -n libicu
Shared libraries for ICU.

%package -n libicu-devel
Summary: Development files for ICU
Requires: libicu%{?_isa} = %{version}-%{release}
Provides: libicu-devel%{?_isa} = %{version}-%{release}
Provides: icu-devel%{?_isa} = %{version}-%{release}
Provides: pkgconfig(icu-i18n) = %{version}
Provides: pkgconfig(icu-uc) = %{version}
Provides: pkgconfig(icu-io) = %{version}

%description -n libicu-devel
Headers and libraries for developing with ICU.

%prep
%oreon_sha256
%autosetup -p1 -n icu-release-%{version}
cp -v -f %{SOURCE1} %{SOURCE2} %{SOURCE3} %{SOURCE4} icu4c/source/data/misc/

%build
cd icu4c/source
%configure --disable-samples --enable-shared --disable-static
%make_build

%install
cd icu4c/source
%make_install
install -D -m 755 %{SOURCE10} %{buildroot}%{_bindir}/icu-config
rm -f %{buildroot}%{_libdir}/*.la
%oreon_autosplit \
  nodevel \
  opt:libicu:%{_libdir}/libicu*.so.* \
  opt:libicu:%{_datadir}/icu \
  opt:libicu-devel:%{_includedir}/unicode \
  opt:libicu-devel:%{_libdir}/libicu*.so \
  opt:libicu-devel:%{_libdir}/pkgconfig/icu-*.pc \
  opt:libicu-devel:%{_libdir}/icu

%check
cd icu4c/source
%make_build check

%oreon_files

%oreon_files -n libicu
%license LICENSE

%oreon_files -n libicu-devel

%changelog
%autochangelog
