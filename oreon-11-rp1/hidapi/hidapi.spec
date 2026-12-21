# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash bc599d295792fe515778f19ce86a49760b0ea5fc114e5258245d470609632bbf
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: hidapi
Version: 0.16.0
Release: 1%{?dist}
Summary: Library for communicating with USB and Bluetooth HID devices
License: GPL-3.0-only OR BSD-3-Clause
URL: https://github.com/libusb/hidapi
Source0: https://github.com/libusb/hidapi/archive/hidapi-0.16.0.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: pkgconfig(libudev)
BuildRequires: pkgconfig(libusb-1.0)
%endif

%description
HIDAPI is a library which allows an application to interface with USB and
Bluetooth HID-class devices on Linux through the hidraw and libusb backends.

%package devel
Summary: Development files for hidapi
Requires: hidapi%{?_isa} = %{version}-%{release}

%description devel
The hidapi-devel package contains libraries and header files for
developing applications that use hidapi.

%prep
%oreon_sha256
%autosetup -n hidapi-hidapi-0.16.0 -p1

%build
%oreon_cmake
%oreon_cmake_build

%install
%oreon_cmake_install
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
%license LICENSE.txt LICENSE-bsd.txt LICENSE-gpl3.txt LICENSE-orig.txt
%doc AUTHORS.txt README.md

%files devel -f %{_builddir}/%{name}-devel.files
