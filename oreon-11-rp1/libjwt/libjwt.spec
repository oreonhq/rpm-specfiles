# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d29e4250d437340b076350e910e69fd5539ef8b92528d0306745cec0e343cc17
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libjwt
Version: 1.12.1
Release: 1%{?dist}
Summary: A Library to implement JSON Web Tokens
License: MPL-2.0
URL: https://github.com/benmcollins/libjwt
Source0: https://github.com/benmcollins/libjwt/archive/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Patch0: without_examples.patch

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: patchelf
BuildRequires: autoconf
BuildRequires: automake
BuildRequires: libtool
BuildRequires: jansson-devel
BuildRequires: openssl-devel
%endif

%description
libjwt is a C library that implements JSON Web Tokens (JWT).

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%oreon_sha256
%autosetup -p1
autoreconf -fi

%build
%oreon_configure --disable-static --without-examples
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
%license LICENSE
%doc *.md

%files devel -f %{_builddir}/%{name}-devel.files
