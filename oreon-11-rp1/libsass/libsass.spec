# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 11f0bb3709a4f20285507419d7618f3877a425c0131ea8df40fe6196129df15d
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libsass
Version: 3.6.6
Release: 1%{?dist}
Summary: LibSass - Sass compiler written in C++
License: MIT
URL: https://github.com/sass/libsass
Source0: https://github.com/sass/libsass/archive/3.6.6/libsass-3.6.6.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: patchelf
BuildRequires: autoconf
BuildRequires: automake
BuildRequires: libtool
%endif

%description
LibSass - Sass compiler written in C++

%package devel
Summary: LibSass - Sass compiler written in C++
Requires: libsass%{?_isa} = %{version}-%{release}

%description devel
LibSass - Sass compiler written in C++

%prep
%oreon_sha256
%autosetup -n libsass-3.6.6 -p1
echo %{version} > VERSION

%build
autoreconf -fi
%oreon_configure \
  --disable-static
%oreon_make

%install
%oreon_make_install
rm -f %{buildroot}%{_libdir}/*.la
find %{buildroot} -type f | while read -r f; do
  file -b "$f" | grep -q '^ELF' || continue
  r=$(patchelf --print-rpath "$f")
  if [ -n "$r" ]; then
    chmod u+w "$f"
    patchelf --remove-rpath "$f"
  fi
done
%oreon_filelist_devel

%files -f %{_builddir}/%{name}.files
%license COPYING LICENSE

%files devel -f %{_builddir}/%{name}-devel.files
