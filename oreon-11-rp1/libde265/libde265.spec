# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 554228bd17788c99a7e63b37ab5634722190e6e2bf60c1dcb01cef328e133905
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libde265
Version:        1.1.3
Release:        %{autorelease}
Summary:        Open H.265 video codec implementation

License:        LGPL-3.0-or-later
URL:            https://github.com/strukturag/libde265
Source0:        %{url}/releases/download/v%{version}/%{name}-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires:  cmake
BuildRequires:  ninja-build
%if !%{with bootstrap}
BuildRequires:  pkgconfig(sdl2)
%endif

%description
libde265 is an open source implementation of the H.265 video codec. It is
written from scratch and has a plain C API to enable a simple integration into
other software. libde265 supports WPP and tile-based multithreading and
includes SSE optimizations.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package        tools
Summary:        Command line tools for %{name}
License:        MIT
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    tools
This package provides the dec265 command line decoder built on %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
 -GNinja \
 -DBUILD_SHARED_LIBS=ON \
 -DENABLE_DECODER=ON \
%if %{with bootstrap}
 -DENABLE_SDL=OFF \
%else
 -DENABLE_SDL=ON \
%endif
 -DENABLE_SHERLOCK265=OFF \
 -Wno-dev

%cmake_build

%install
%cmake_install

%files
%license COPYING
%doc AUTHORS NEWS README.md
%{_libdir}/libde265.so.0{,.*}

%files devel
%{_includedir}/libde265/
%{_libdir}/cmake/libde265/
%{_libdir}/pkgconfig/libde265.pc
%{_libdir}/libde265.so

%files tools
%license dec265/COPYING
%{_bindir}/dec265

%changelog
%autochangelog
