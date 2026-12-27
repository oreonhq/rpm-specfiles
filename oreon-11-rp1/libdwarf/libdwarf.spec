# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 099e338ee44e4e34817c8ecce5a88c591dc03a60abeb86f9180f0b89357821a8
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:          libdwarf
Epoch:         1
Version:       2.3.4
Release:       %{autorelease}
Summary:       Library to access the DWARF Debugging file format 

License:       LGPL-2.1-only AND BSD-2-Clause-FreeBSD
URL:           https://www.prevanders.net/dwarf.html
Source0:       https://www.prevanders.net/%{name}-%{version}.tar.xz
Patch:         libdwarf-both.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: meson
BuildRequires: python3

%description
Library to access the DWARF debugging file format which supports
source level debugging of a number of procedural languages, such as C, C++,
and Fortran.  Please see http://www.dwarfstd.org for DWARF specification.

%package devel
Summary:       Library and header files of libdwarf
License:       LGPL-2.1-only AND BSD-2-Clause-FreeBSD
Requires:      %{name} = %{epoch}:%{version}-%{release}

%description devel
Development package containing library and header files of libdwarf.

%package static
Summary:       Static libdwarf library
License:       LGPL-2.1-only AND BSD-2-Clause-FreeBSD
Requires:      %{name}-devel = %{epoch}:%{version}-%{release}

%description static
Static libdwarf library.

%package tools
Summary:       Tools for accessing DWARF debugging information
License:       GPL-2.0-only AND BSD-2-Clause-FreeBSD
Requires:      %{name} = %{epoch}:%{version}-%{release}

%description tools
C++ version of dwarfdump (dwarfdump2) command-line utilities 
to access DWARF debug information.

%prep
%oreon_sha256
%autosetup -p1

%build
%meson -Ddwarfgen=true --default-library=both
%meson_build

%install
%meson_install
%oreon_autosplit \
  opt:static:%{_libdir}/libdwarf.a \
  opt:static:%{_libdir}/libdwarfp.a \
  opt:tools:%{_bindir}/dwarfdump \
  opt:tools:%{_bindir}/dwarfgen \
  opt:tools:%{_datadir}/dwarfdump/dwarfdump.conf \
  opt:tools:%{_mandir}/man1/dwarfdump.1* \
  opt:tools:%{_mandir}/man1/dwarfgen.1*

%check
%meson_test

%oreon_files
%doc src/lib/libdwarf/ChangeLog src/lib/libdwarf/README
%license src/lib/libdwarf/COPYING src/lib/libdwarf/LIBDWARFCOPYRIGHT src/lib/libdwarf/LGPL.txt

%oreon_files static

%oreon_files devel
%doc doc/*.pdf

%oreon_files tools
%license src/bin/dwarfdump/COPYING src/bin/dwarfdump/DWARFDUMPCOPYRIGHT src/bin/dwarfdump/GPL.txt

%changelog
%autochangelog
