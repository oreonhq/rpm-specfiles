# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d0967a1348c85dfde363bb52610403be898171493100561efa0dd05d5fd1ae50
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global _lto_cflags %{nil}
%global commit 0480cb05fa188d37ae87e8f4fd8f1aea3711f7ee
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global snapdate 20250831
%global somajor 165

Name:           x264
Version:        0.%{somajor}^%{snapdate}git%{shortcommit}
Release:        %{autorelease}
Summary:        Library and command line tool for encoding H.264/AVC video streams

License:        GPL-2.0-or-later
URL:            https://www.videolan.org/developers/x264.html
Source0:        https://code.videolan.org/videolan/x264/-/archive/%{commit}/x264-%{commit}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc
BuildRequires: make
BuildRequires: binutils
BuildRequires: nasm >= 2.13
BuildRequires: pkgconfig(bash-completion)

Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description
x264 is a free software library and command line application for encoding
video streams into the H.264/MPEG-4 AVC compression format.

%package        libs
Summary:        Library for encoding H.264/AVC video streams

%description    libs
This package provides the x264 shared library for encoding video streams into
the H.264/MPEG-4 AVC compression format.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use the x264 library.

%prep
%oreon_sha256
%autosetup -p1 -n x264-%{commit}

%build
%set_build_flags
%ifarch x86_64
export AS=nasm
%else
export AS="${CC}"
%endif
./configure \
 --prefix=%{_prefix} \
 --libdir=%{_libdir} \
 --enable-shared \
 --enable-pic \
 --disable-avs \
 --disable-lavf \
 --disable-swscale \
 --disable-ffms \
 --disable-gpac \
 --disable-lsmash \
 --enable-bashcompletion \
 --bashcompletionsdir=%{_datadir}/bash-completion/completions

%make_build

%install
%make_install

%files
%license COPYING
%doc AUTHORS
%{_bindir}/x264
%{_datadir}/bash-completion/completions/x264

%files libs
%license COPYING
%{_libdir}/libx264.so.%{somajor}

%files devel
%doc doc/ratecontrol.txt doc/regression_test.txt doc/standards.txt doc/threads.txt doc/vui.txt
%{_includedir}/x264.h
%{_includedir}/x264_config.h
%{_libdir}/libx264.so
%{_libdir}/pkgconfig/x264.pc

%changelog
%autochangelog
