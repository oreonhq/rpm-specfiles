# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f3315f675d18770f25dea8ed04b20b8fc80efb00f60c37ee5e815f9c3776e7f3
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: osinfo-db-tools
Version: 1.12.0
Release: 1%{?dist}
Summary: Tools for managing the osinfo database
License: GPL-2.0-or-later
URL: https://libosinfo.org/
Source0: https://gitlab.com/libosinfo/osinfo-db-tools/-/releases/v1.12.0/downloads/osinfo-db-tools-1.12.0.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: gettext
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: libxml2-devel
BuildRequires: libxslt-devel
BuildRequires: libsoup3-devel
BuildRequires: libarchive-devel
BuildRequires: json-glib-devel
BuildRequires: perl-podlators
%endif

%description
This package provides tools for managing the database of information about
operating systems for use with virtualization provisioning tools.

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson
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
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc NEWS README
