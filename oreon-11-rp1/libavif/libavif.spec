# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2b645287340ba5a631d268b551dc2d72bd73ac33335962dd36dcdb6d8366921d
%global source1_hash 7727b0498851e5b6a6fcd734eb667a8a231897e2c86a357aec51cc0664813060
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond bootstrap 0

%global libargparse_url     https://github.com/maryla-uc/libargparse
%global libargparse_commit  ee74d1b53bd680748af14e737378de57e2a0a954

%if %{with bootstrap}
%bcond aom 0
%bcond svt 0
%else
%bcond aom 1
%bcond svt 1
%endif

%bcond rav1e 1
%bcond gtest 1
%bcond check 1

Name:           libavif
Version:        1.4.2
Release:        %{autorelease}
Summary:        Library for encoding and decoding .avif files

License:        BSD-2-Clause AND IJG AND Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/AOMediaCodec/libavif
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
Source:         %{libargparse_url}/archive/%{libargparse_commit}/libargparse-%{libargparse_commit}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires:  cmake
%{?with_check:%{?with_gtest:BuildRequires:  gtest-devel}}
BuildRequires:  nasm
%{?with_aom:BuildRequires:  pkgconfig(aom)}
BuildRequires:  pkgconfig(dav1d)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(libyuv)
%{?with_rav1e:BuildRequires:  pkgconfig(rav1e)}
%{?with_svt:BuildRequires:  pkgconfig(SvtAv1Enc)}
BuildRequires:  pkgconfig(zlib)

Obsoletes:      avif-pixbuf-loader < %{version}-%{release}

%description
This library aims to be a friendly, portable C implementation of the AV1 Image
File Format, as described here:

https://aomediacodec.github.io/av1-avif/

%package        devel
Summary:        Development files for libavif
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
This package holds the development files for libavif.

%package        tools
Summary:        Tools to encode and decode AVIF files

%description    tools
This library aims to be a friendly, portable C implementation of the AV1 Image
File Format, as described here:

https://aomediacodec.github.io/av1-avif/

This package holds the commandline tools to encode and decode AVIF files.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -p1
mkdir -p ext/libargparse
tar --strip-components=1 -xvf %{S:1} -C ext/libargparse

%build
%cmake \
     -DCMAKE_BUILD_TYPE=RelWithDebInfo           \
     -DAVIF_BUILD_APPS=1                         \
     %{?with_check:-DAVIF_BUILD_TESTS=1 %{?with_gtest:-DAVIF_GTEST=SYSTEM}} \
     %{?with_aom:-DAVIF_CODEC_AOM=SYSTEM}        \
     -DAVIF_CODEC_DAV1D=SYSTEM                   \
     %{?with_rav1e:-DAVIF_CODEC_RAV1E=SYSTEM}    \
     %{?with_svt:-DAVIF_CODEC_SVT=SYSTEM}        \
     -DAVIF_LIBXML2=SYSTEM

%cmake_build

%install
%cmake_install

%if %{with check}
%check
%ctest %["%_arch" == "s390x" ? "|| :" : ""]
%endif

%files
%license LICENSE
%{_libdir}/libavif.so.16*

%files devel
%{_libdir}/libavif.so
%{_includedir}/avif/
%{_libdir}/cmake/libavif/
%{_libdir}/pkgconfig/libavif.pc

%files tools
%doc CHANGELOG.md README.md
%{_bindir}/avifdec
%{_bindir}/avifenc
%{_bindir}/avifgainmaputil

%changelog
%autochangelog
