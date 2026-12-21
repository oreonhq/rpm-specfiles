# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d54ad936ceb654e99f59b0227e4d1974b858970d250d98c6484abcfdc8334722
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libjcat
Version: 0.2.6
Release: 1%{?dist}
Summary: Library for reading and writing Jcat files
License: LGPL-2.1-or-later
URL: https://github.com/hughsie/libjcat
Source0: https://github.com/hughsie/libjcat/releases/download/0.2.6/libjcat-0.2.6.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gtk-doc
BuildRequires: gobject-introspection-devel
BuildRequires: vala
BuildRequires: gnutls-utils
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(json-glib-1.0)
BuildRequires: pkgconfig(gnutls)
BuildRequires: pkgconfig(gpgme)
%endif

%description
This library allows reading and writing gzip-compressed JSON catalog files,
which can be used to store GPG, PKCS-7 and SHA-256 checksums for each file.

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
%oreon_meson -Dgtkdoc=true -Dtests=false
%oreon_meson_build

%install
%oreon_meson_install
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
%doc README.md

%files devel -f %{_builddir}/%{name}-devel.files
