# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 62352c7795e231dfce044beb96156065a05a05c974e5de9e023d688d8ff675d7
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: libvncserver
Version: 0.9.15
Release: 1%{?dist}
Summary: Library to make writing a VNC server easy
License: GPL-2.0-or-later
URL: https://github.com/LibVNC/libvncserver
Source0: https://github.com/LibVNC/libvncserver/archive/LibVNCServer-%{version}.tar.gz
Patch0: 0001-libvncserver-Add-API-to-add-custom-I-O-entry-points.patch
Patch1: 0002-libvncserver-Add-channel-security-handlers.patch
Patch2: 0004-libvncclient-fix-memory-leak-in-CompressClipData.patch
Patch3: libvncserver-LibVNCServer-0.9.13-system-crypto-policy.patch

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: gcc-c++
BuildRequires: gnutls-devel
BuildRequires: systemd-devel
BuildRequires: libX11-devel
BuildRequires: libXdamage-devel
BuildRequires: libXext-devel
BuildRequires: libXrandr-devel
BuildRequires: libXtst-devel
BuildRequires: libXinerama-devel
BuildRequires: libXfixes-devel
BuildRequires: openssl-devel
BuildRequires: zlib-devel
BuildRequires: libjpeg-turbo-devel
BuildRequires: libpng-devel
BuildRequires: libgcrypt-devel
BuildRequires: lzo-devel
BuildRequires: cyrus-sasl-devel
BuildRequires: libxcb-devel
BuildRequires: xcb-util-keysyms-devel
%endif

%description
LibVNCServer makes writing a VNC server (or more correctly, a program
exporting a framebuffer via the Remote Frame Buffer protocol) easy.

It hides the programmer from the tedious tasks of managing clients and
protocol details.

%package devel
Summary: Development files for %{name}
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%oreon_sha256
%autosetup -n libvncserver-LibVNCServer-%{version} -p1

%build
%oreon_cmake \
  -DCMAKE_SKIP_RPATH=ON \
  -DBUILD_STATIC_LIBS=OFF \
  -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
  -DWITH_EXAMPLES=OFF \
  -DWITH_TESTS=OFF
%oreon_cmake_build

%install
%oreon_cmake_install
%oreon_filelist_devel

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc AUTHORS ChangeLog NEWS* README* CONTRIBUTING.md HISTORY.md SECURITY.md

%files devel -f %{_builddir}/%{name}-devel.files
