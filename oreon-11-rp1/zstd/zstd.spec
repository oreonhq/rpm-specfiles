# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2ba599ae2a257976278e7e71e998433a387bfd18aa7b78678229fd5d84f5e9b8

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
# enable asm implementations by default
%bcond_without asm

# enable .lz4 support by default
%bcond_without lz4

# enable .xz/.lzma support by default
%bcond_without lzma

# enable .gz support by default
%bcond_without zlib

# enable pzstd support by default
%bcond_without pzstd

%bcond gtest 1

Name:           zstd
Version:        1.6.0
Release:        1%{?dist}
Summary:        Zstd compression library

License:        BSD-3-Clause OR GPL-2.0-only
URL:            https://github.com/facebook/zstd
Source0:        https://github.com/facebook/zstd/releases/download/v%{version}/zstd-%{version}.tar.gz


BuildRequires:  cmake
BuildRequires:  make
BuildRequires:  gcc %{?with_gtest:gtest-devel}
%if %{with lz4}
BuildRequires:  lz4-devel
%endif
%if %{with lzma}
BuildRequires:  xz-devel
%endif
%if %{with pzstd}
BuildRequires:  gcc-c++
%endif
%if %{with zlib}
BuildRequires:  zlib-devel
%endif
%bcond_with execstack
%if %{with execstack}
BuildRequires:  execstack
%endif
BuildRequires:  oreon-rpm-macros
BuildRequires:  ninja-build

%description
Zstd, short for Zstandard, is a fast lossless compression algorithm,
targeting real-time compression scenarios at zlib-level compression ratio.

%package -n lib%{name}
Summary:        Zstd shared library

%description -n lib%{name}
Zstandard compression shared library.

%package -n lib%{name}-devel
Summary:        Header files for Zstd library
Requires:       lib%{name}%{?_isa} = %{version}-%{release}

%package -n lib%{name}-static
Summary:        Static variant of the Zstd library
Requires:       lib%{name}-devel = %{version}-%{release}

%description -n lib%{name}-devel
Header files for Zstd library.

%description -n lib%{name}-static
Static variant of the Zstd library.

%prep
%oreon_sha256

%setup -q
find -name .gitignore -delete

%build
%if !%{with asm}
export CPPFLAGS=-DZSTD_DISABLE_ASM
%endif
%global _vpath_srcdir build/cmake
%global _vpath_builddir build/shared
%cmake %{?with_pzstd:-DZSTD_BUILD_CONTRIB=ON} -DZSTD_BUILD_STATIC=NO -DZSTD_PROGRAMS_LINK_SHARED=YES %{?with_zlib:-DZSTD_ZLIB_SUPPORT=ON} %{?with_lzma:-DZSTD_LZMA_SUPPORT=ON} %{?with_lz4:-DZSTD_LZ4_SUPPORT=ON}
%cmake_build
%global _vpath_builddir build/static
%cmake %{?with_pzstd:-DZSTD_BUILD_CONTRIB=ON} -DZSTD_BUILD_SHARED=NO -DBUILD_TESTING=YES %{?with_zlib:-DZSTD_ZLIB_SUPPORT=ON} %{?with_lzma:-DZSTD_LZMA_SUPPORT=ON} %{?with_lz4:-DZSTD_LZ4_SUPPORT=ON}
%cmake_build

%install
%global _vpath_builddir build/static
%cmake_install
# Install shared second so that cmake config files reference the shared library
%global _vpath_builddir build/shared
%cmake_install
%if %{with pzstd}
install -D -m644 programs/%{name}.1 %{buildroot}%{_mandir}/man1/p%{name}.1
%endif
%oreon_autosplit \
  nodevel \
  lib%{name}:%{_libdir}/libzstd.so.* \
  lib%{name}-static:%{_libdir}/libzstd.a \
  lib%{name}-devel:%{_includedir} \
  lib%{name}-devel:%{_libdir}/pkgconfig \
  lib%{name}-devel:%{_libdir}/cmake \
  lib%{name}-devel:%{_libdir}/libzstd.so

%check
%if %{with execstack}
execstack %{_vpath_builddir}/lib/libzstd.so.1
%endif

%global _vpath_builddir build/static
%ctest --verbose
%if %{with pzstd} && %{with gtest}
# No pzstd tests with the cmake build at the moment
export CFLAGS="$RPM_OPT_FLAGS"
export LDFLAGS="$RPM_LD_FLAGS"
export CXXFLAGS="$RPM_OPT_FLAGS"
make PZSTD_CXX_STD=-std=c++17 -C contrib/pzstd tests check
%endif

%oreon_files
%doc CHANGELOG README.md
%license COPYING LICENSE

%oreon_files -n lib%{name}
%license COPYING LICENSE

%oreon_files -n lib%{name}-devel

%oreon_files -n lib%{name}-static

%ldconfig_scriptlets -n lib%{name}


%changelog
%autochangelog
