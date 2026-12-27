# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ba2050017be82bac2b18b0bb0e27f1991fc2365cbe5ad5582e05371c617ab1cb
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond mingw 0
%bcond mingw_utils 0

Name:          libdeflate
Version:       1.27
Release:        %{autorelease}
Summary:       Fast implementation of DEFLATE, gzip, and zlib

License:       MIT
URL:           https://github.com/ebiggers/libdeflate
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

Patch:         libdeflate-mingw-libver.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc
BuildRequires: cmake

BuildRequires: zlib-devel

%if %{with mingw}
BuildRequires: mingw32-filesystem
BuildRequires: mingw32-gcc

BuildRequires: mingw64-filesystem
BuildRequires: mingw64-gcc
%endif

%description
libdeflate is a library for fast, whole-buffer DEFLATE-based compression and
decompression, supporting DEFLATE, gzip, and zlib.

%package devel
Summary:       Development files for libdeflate
Requires:      %{name}%{?_isa} = %{version}-%{release}

%description devel
Development files for libdeflate.

%package utils
Summary:       Binaries from libdeflate
Requires:      %{name}%{?_isa} = %{version}-%{release}

%description utils
Binaries from libdeflate.

%if %{with mingw}
%package -n mingw32-%{name}
Summary:       MinGW Windows %{name} library
BuildArch:     noarch

%if %{without mingw_utils}
Obsoletes:     mingw32-%{name}-utils < 1.25-4
%endif

%description -n mingw32-%{name}
MinGW Windows %{name} library.

%if %{with mingw_utils}
%package -n mingw32-%{name}-utils
Summary:       MinGW Windows %{name} binaries
BuildArch:     noarch

%description -n mingw32-%{name}-utils
MinGW Windows %{name} binaries.
%endif

%package -n mingw64-%{name}
Summary:       MinGW Windows %{name} library
BuildArch:     noarch

%if %{without mingw_utils}
Obsoletes:     mingw64-%{name}-utils < 1.25-4
%endif

%description -n mingw64-%{name}
MinGW Windows %{name} library.

%if %{with mingw_utils}
%package -n mingw64-%{name}-utils
Summary:       MinGW Windows %{name} binaries
BuildArch:     noarch

%description -n mingw64-%{name}-utils
MinGW Windows %{name} binaries.
%endif

%{?mingw_debug_package}
%endif

%prep
%oreon_sha256
%autosetup -p1

%build
cmake_opts="\
    -DLIBDEFLATE_BUILD_STATIC_LIB:BOOL=OFF \
    -DLIBDEFLATE_BUILD_SHARED_LIB:BOOL=ON \
    -DLIBDEFLATE_COMPRESSION_SUPPORT:BOOL=ON \
    -DLIBDEFLATE_DECOMPRESSION_SUPPORT:BOOL=ON \
    -DLIBDEFLATE_ZLIB_SUPPORT:BOOL=ON \
    -DLIBDEFLATE_GZIP_SUPPORT:BOOL=ON \
    -DLIBDEFLATE_FREESTANDING:BOOL=OFF \
    -DLIBDEFLATE_BUILD_GZIP:BOOL=ON \
    -DLIBDEFLATE_USE_SHARED_LIBS:BOOL=ON"

%cmake $cmake_opts -DLIBDEFLATE_BUILD_TESTS:BOOL=ON
%cmake_build

%if %{with mingw}
%mingw_cmake $cmake_opts \
%if %{without mingw_utils}
    -DLIBDEFLATE_BUILD_GZIP:BOOL=OFF \
%endif
    -DLIBDEFLATE_BUILD_TESTS:BOOL=OFF
%mingw_make
%endif

%install
%cmake_install

%if %{with mingw}
%mingw_make_install
%mingw_debug_install_post
%endif
%oreon_autosplit \
  opt:mingw32-%{name}-utils:%{mingw32_bindir}/*.exe \
  opt:mingw32-%{name}:%{mingw32_prefix} \
  opt:mingw64-%{name}-utils:%{mingw64_bindir}/*.exe \
  opt:mingw64-%{name}:%{mingw64_prefix} \
  utils:%{_bindir}

%check
%ctest

%oreon_files
%doc NEWS.md README.md
%license COPYING

%oreon_files devel

%oreon_files utils

%if %{with mingw}
%oreon_files -n mingw32-%{name}

%if %{with mingw_utils}
%oreon_files -n mingw32-%{name}-utils
%endif

%oreon_files -n mingw64-%{name}

%if %{with mingw_utils}
%oreon_files -n mingw64-%{name}-utils
%endif
%endif


%changelog
%autochangelog
