# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 71af7b9799856d8b03619df3949e9c1be9703f8de0795af71399ba283cb27aac
%global source1_hash 3e596155744af055a77fc433c703d54e3ea9212246287b5b1436a6beac060f16
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_without compat

%global compat_soname libminizip.so.1

%global minizip_ver 1.2.13
%global minizip_obsoletes 1.3
%global minizip_ng_ver 3.0.7
%global minizip_ng_obsoletes 3.0.7-5

Name:           minizip-ng
Version:        4.2.2
Release:        %{autorelease}
Summary:        Minizip-ng contrib in zlib-ng with the latest bug fixes and advanced features

License:        Zlib
URL:            https://github.com/nmoinvaz/%{name}
Source0:        https://github.com/nmoinvaz/%{name}/archive/%{version}/%{name}-%{version}.tar.gz
Patch0:         minizip-ng-4.0.7-openssl_no_engine.patch
Source1:        https://github.com/ip7z/7zip/releases/download/26.00/7z2600-src.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: libbsd-devel
BuildRequires: zlib-devel
BuildRequires: bzip2-devel
BuildRequires: libzstd-devel
BuildRequires: xz-devel
BuildRequires: ninja-build

%description
Minizip-ng zlib-ng contribution that includes:
* AES encryption
* I/O buffering
* PKWARE disk splitting
It also has the latest bug fixes that having been found all over the internet.

%package devel
Summary:    Development files for %{name}
Requires:   %{name}%{?_isa} = %{version}-%{release}
Requires:   zlib-devel

%description devel
Development files for %{name} library.

%if %{with compat}

%package       compat
Summary:       Minizip implementation provided by %{name}
Provides:      minizip = %{minizip_ver}
Provides:      minizip-compat%{?_isa} = %{minizip_ver}
Obsoletes:     minizip-compat < %{minizip_obsoletes}
Provides:      minizip-ng = %{minizip_ng_ver}
Obsoletes:     minizip-ng < %{minizip_ng_obsoletes}

Provides: minizip <= %{version}-%{release}
Obsoletes: minizip < 3.0.3

%description   compat
minizip-ng is a minizip replacement that provides optimizations for "next generation"
systems.
The %{name}-compat package contains the library that is API and binary
compatible with minizip.

%package       compat-devel
Summary:       Development files for %{name}-compat
Requires:      %{name}-compat%{?_isa} = %{version}-%{release}
Provides:      minizip-compat-devel = %{minizip_ver}
Provides:      minizip-compat-devel%{?_isa} = %{minizip_ver}
Obsoletes:     minizip-compat-devel < %{minizip_obsoletes}
Provides:      minizip-ng-devel = %{minizip_ng_ver}
Obsoletes:     minizip-ng-devel < %{minizip_ng_obsoletes}

Provides: minizip-devel <= %{version}-%{release}
Obsoletes: minizip-devel < 3.0.3

%description   compat-devel
The %{name}-compat-devel package contains libraries and header files for
developing application that use minizip.

%endif

%prep
%oreon_sha256
echo "%{source1_hash}  %{SOURCE1}" | sha256sum -c -
%autosetup -p 1 -n %{name}-%{version}
mkdir -p ppmd-src
tar -xf %{SOURCE1} -C ppmd-src

%build

cat <<_EOF_
_EOF_

%global __cmake_builddir %{_vpath_builddir}
%cmake \
  -DMZ_BUILD_TESTS:BOOL=ON \
  -DSKIP_INSTALL_BINARIES:BOOL=ON \
  -DCMAKE_INSTALL_INCLUDEDIR=include \
  -DCMAKE_INSTALL_LIBDIR=%{_libdir} \
  -DMZ_FORCE_FETCH_LIBS:BOOL=OFF \
  -DMZ_COMPAT:BOOL=OFF \
  -DFETCHCONTENT_SOURCE_DIR_PPMD=%{_builddir}/%{name}-%{version}/ppmd-src

%cmake_build

%if %{with compat}
cat <<_EOF_
_EOF_

%global __cmake_builddir %{_vpath_builddir}-compat
%cmake \
  -DMZ_BUILD_TESTS:BOOL=ON \
  -DSKIP_INSTALL_BINARIES:BOOL=ON \
  -DCMAKE_INSTALL_INCLUDEDIR=include \
  -DCMAKE_INSTALL_LIBDIR=%{_libdir} \
  -DMZ_FORCE_FETCH_LIBS:BOOL=OFF \
  -DMZ_COMPAT:BOOL=ON \
  -DFETCHCONTENT_SOURCE_DIR_PPMD=%{_builddir}/%{name}-%{version}/ppmd-src

%cmake_build
%endif

%install
%global __cmake_builddir %{_vpath_builddir}
%cmake_install

%if %{with compat}
%global __cmake_builddir %{_vpath_builddir}-compat
%cmake_install
%endif
%oreon_autosplit \
  opt:compat:%{_libdir}/libminizip.so.* \
  opt:compat-devel:%{_libdir}/libminizip.so \
  opt:compat-devel:%{_libdir}/pkgconfig/minizip.pc \
  opt:compat-devel:%{_libdir}/cmake/minizip \
  opt:compat-devel:%{_includedir}/minizip

%oreon_files
%license LICENSE
%doc README.md

%oreon_files devel

%if %{with compat}
%oreon_files compat

%oreon_files compat-devel
%endif


%changelog
%autochangelog
