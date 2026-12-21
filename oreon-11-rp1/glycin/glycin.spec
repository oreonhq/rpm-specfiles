# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6a114aa1117ec2d7bd578c8cefd235d993304dedfd1a62575dc31be9a146b791
%global source1_hash a0c6e29d120373093bf7500c9d1b2eaf11ec477b20ef597beb8e3f7efa69a934
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: glycin
Version: 2.2.6
Release: 1%{?dist}
Summary: Sandboxed and extendable image decoding
License: MPL-2.0 OR LGPL-2.1-or-later
URL: https://download.gnome.org
Source0: https://download.gnome.org/sources/glycin/2.2/glycin-%{version}.tar.xz
Source1: glycin-%{version}-vendor.tar.xz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: gcc
BuildRequires: gcc-c++
BuildRequires: glibc-devel
BuildRequires: patchelf
BuildRequires: cargo
BuildRequires: rust
BuildRequires: vala
BuildRequires: gettext
BuildRequires: bubblewrap
BuildRequires: pkgconfig(cairo) >= 1.17.0
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(gtk4)
BuildRequires: pkgconfig(libheif) >= 1.20.0
BuildRequires: pkgconfig(libjxl) >= 0.11.1
BuildRequires: pkgconfig(librsvg-2.0) >= 2.52.0
BuildRequires: pkgconfig(libseccomp)
BuildRequires: pkgconfig(gobject-introspection-1.0)
%endif

Requires: bubblewrap
Provides: glycin-loaders = %{version}-%{release}
Provides: glycin-libs = %{version}-%{release}
Provides: glycin-gtk4-libs = %{version}-%{release}
Provides: glycin-thumbnailer = %{version}-%{release}

%description
Glycin allows to decode, edit, and create images and read metadata in a sandbox.

%package devel
Summary: Development files for glycin
Requires: glycin%{?_isa} = %{version}-%{release}
Provides: glycin-gtk4-devel = %{version}-%{release}

%description devel
Headers, the pkg-config files and the introspection data for glycin.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -p1
tar -xf %{SOURCE1}

%build
%oreon_cargo_prep vendor
%oreon_meson -Dtests=false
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
%license LICENSE LICENSE-LGPL-2.1 LICENSE-MPL-2.0

%files devel -f %{_builddir}/%{name}-devel.files
