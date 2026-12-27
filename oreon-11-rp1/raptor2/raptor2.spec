# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 089db78d7ac982354bdbf39d973baf09581e6904ac4c92a98c5caadb3de44680
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Summary: RDF Parser Toolkit for Redland
Name:    raptor2
Version: 2.0.16
Release: 1%{?dist}

License: GPL-2.0-or-later OR LicenseRef-Callaway-LGPLv2+ OR Apache-2.0
Source0:        http://download.librdf.org/source/raptor2-%{version}.tar.gz
URL:     http://librdf.org/raptor/


Patch5: raptor2-libxml2.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires: make
BuildRequires: curl-devel
BuildRequires: gtk-doc
BuildRequires: libicu-devel
BuildRequires: pkgconfig(libxslt)
BuildRequires: yajl-devel

Conflicts: raptor < 1.4.21-10

%description
Raptor is the RDF Parser Toolkit for Redland that provides
a set of standalone RDF parsers, generating triples from RDF/XML
or N-Triples.

%package devel
Summary: Development files for %{name} 
Requires: %{name}%{?_isa} = %{version}-%{release}
%description devel
%{summary}.

%prep
%oreon_sha256
%autosetup -p1

%if "%{_libdir}" != "/usr/lib"
sed -i -e 's|"/lib /usr/lib|"/%{_lib} %{_libdir}|' configure
%endif

%build

%define distrooptions --with-yajl=yes

%configure \
  --disable-static \
  --enable-release \
  --with-icu-config=/usr/bin/icu-config \
  %{distrooptions}

%make_build

%install
%make_install

rm -fv %{buildroot}%{_libdir}/lib*.la
%oreon_autosplit \
  opt:devel:%{_mandir}/man3/libraptor2* \
  opt:devel:%{_datadir}/gtk-doc/html/raptor2/

%check
export PKG_CONFIG_PATH=%{buildroot}%{_datadir}/pkgconfig:%{buildroot}%{_libdir}/pkgconfig
test "$(pkg-config --modversion raptor2)" = "%{version}"
make check 

%ldconfig_scriptlets

%oreon_files
%doc AUTHORS ChangeLog NEWS README
%license COPYING* LICENSE.txt LICENSE-2.0.txt

%oreon_files devel
%doc UPGRADING.html

%changelog
%autochangelog
