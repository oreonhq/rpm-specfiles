# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash af5edd307dcfa52dc3a242d13b7cc756e90a71640caf332efbad960e21649ae4
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: iio-sensor-proxy
Version: 3.9
Release: 1%{?dist}
Summary: IIO sensors to D-Bus proxy
License: GPL-3.0-or-later
URL: https://gitlab.freedesktop.org/hadess/iio-sensor-proxy
Source0: https://gitlab.freedesktop.org/hadess/iio-sensor-proxy/-/archive/%{version}/iio-sensor-proxy-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: pkgconfig(gio-2.0) >= 2.76
BuildRequires: pkgconfig(gudev-1.0) >= 237
BuildRequires: pkgconfig(polkit-gobject-1) >= 0.91
BuildRequires: pkgconfig(udev)
BuildRequires: pkgconfig(systemd)
%endif

%description
IIO sensors to D-Bus proxy

%package devel
Summary: IIO sensors to D-Bus proxy
Requires: iio-sensor-proxy%{?_isa} = %{version}-%{release}

%description devel
IIO sensors to D-Bus proxy

%prep
%oreon_sha256
%autosetup -p1

%build
%oreon_meson -Dssc-support=disabled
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
