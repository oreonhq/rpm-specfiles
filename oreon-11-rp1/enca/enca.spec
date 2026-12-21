# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3a487eca40b41021e2e4b7a6440b97d822e6532db5464471f572ecf77295e8b8
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: enca
Version: 1.19
Release: 1%{?dist}
Summary: Character set analyzer and detector
License: GPL-2.0-only
URL: https://cihar.com/software/enca/
Source0: http://dl.cihar.com/enca/enca-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: patchelf
%endif

%description
Enca is an Extremely Naive Charset Analyser. It detects the character set
and encoding of text files and can also convert them, if you ask it to.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_configure \
  --disable-dependency-tracking \
  --disable-rpath \
  --without-librecode \
  --disable-external \
  --disable-static \
  --disable-gtk-doc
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
%license COPYING
%doc AUTHORS ChangeLog NEWS README THANKS TODO

%files devel -f %{_builddir}/%{name}-devel.files
