# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 23caf8439ba063091da226e7a1774915848105ff47ebdbe7773fffa21a094692
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: gst-editing-services
Version: 1.28.9
Release: 1%{?dist}
Summary: GStreamer editing services
License: GPL-2.0-or-later AND LGPL-2.0-or-later
URL: https://gstreamer.freedesktop.org/modules/gst-editing-services.html
Source0: https://gstreamer.freedesktop.org/src/gst-editing-services/gst-editing-services-%{version}.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: flex
BuildRequires: gobject-introspection-devel
BuildRequires: python3-devel
BuildRequires: python3-gobject-devel
BuildRequires: pkgconfig(bash-completion)
BuildRequires: pkgconfig(gstreamer-1.0)
BuildRequires: pkgconfig(gstreamer-plugins-base-1.0)
BuildRequires: pkgconfig(gstreamer-plugins-bad-1.0)
BuildRequires: pkgconfig(gstreamer-pbutils-1.0)
%endif

%description
This is a high-level library for facilitating the creation of audio/video
non-linear editors.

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
%oreon_meson -Dvalidate=disabled -Ddoc=disabled -Dtests=disabled -Dexamples=disabled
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
%license AUTHORS
%license COPYING
%license COPYING.LIB
%doc ChangeLog README

%files devel -f %{_builddir}/%{name}-devel.files
