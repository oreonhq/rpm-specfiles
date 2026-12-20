# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a026ef34c31b25975275cc29a5e4eba2b54524769672095a5228098a08acd82c
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: fprintd
Version: 1.94.5
Release: 1%{?dist}
Summary: D-Bus service for fingerprint reader access
License: GPL-2.0-or-later
URL: https://gitlab.freedesktop.org/libfprint/fprintd
Source0: https://gitlab.freedesktop.org/libfprint/fprintd/-/archive/v%{version}/fprintd-v%{version}.tar.gz

Requires: polkit
Requires: dbus

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(gio-2.0) >= 2.64
BuildRequires: pkgconfig(gio-unix-2.0) >= 2.64
BuildRequires: pkgconfig(glib-2.0) >= 2.64
BuildRequires: pkgconfig(gmodule-2.0) >= 2.64
BuildRequires: pkgconfig(libfprint-2) >= 1.94.9
BuildRequires: pkgconfig(libsystemd)
BuildRequires: pkgconfig(polkit-gobject-1) >= 0.91
BuildRequires: pkgconfig(systemd) >= 235
BuildRequires: pam-devel
BuildRequires: gettext
BuildRequires: python3
%endif

%description
D-Bus service for fingerprint reader access

%package devel
Summary: D-Bus service for fingerprint reader access
Requires: fprintd%{?_isa} = %{version}-%{release}

%description devel
D-Bus service for fingerprint reader access

%prep
%oreon_sha256
%autosetup -n fprintd-v%{version} -p1

%build
%oreon_meson -Dman=false -Dgtk_doc=false -Dpam_modules_dir=%{_libdir}/security
%oreon_meson_build

%install
%oreon_meson_install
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

%files devel -f %{_builddir}/%{name}-devel.files
