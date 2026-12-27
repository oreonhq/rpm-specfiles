# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4f11c512053d7bab8d9e9b89bde3575add3e4c50a383b42ef6cb837035fc5a7c

%{?mingw_package_header}

Name: mingw-zlib
Version: 1.4
Release: 1%{?dist}
Summary: MinGW Windows zlib compression library
License: Zlib
URL: https://www.zlib.net/
Source0: https://github.com/madler/zlib/releases/download/v%{version}/zlib-%{version}.tar.xz
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: mingw32-binutils
BuildRequires: mingw32-filesystem
BuildRequires: mingw32-gcc
BuildRequires: mingw64-binutils
BuildRequires: mingw64-filesystem
BuildRequires: mingw64-gcc

%description
Cross-compiled zlib compression libraries for Windows.

%package -n mingw32-zlib
Summary: MinGW Windows 32-bit zlib compression library

%description -n mingw32-zlib
Cross-compiled 32-bit zlib compression library for Windows.

%package -n mingw64-zlib
Summary: MinGW Windows 64-bit zlib compression library

%description -n mingw64-zlib
Cross-compiled 64-bit zlib compression library for Windows.

%{?mingw_debug_package}

%prep
%oreon_sha256
%autosetup -n zlib-%{version}

%build
%mingw_cmake \
  -G Ninja \
  -DZLIB_BUILD_STATIC=OFF \
  -DZLIB_BUILD_TESTING=ON
%mingw_ninja

%install
%mingw_ninja_install
%mingw_debug_install_post
rm -rf %{buildroot}%{mingw32_mandir}
rm -rf %{buildroot}%{mingw64_mandir}
rm -rf %{buildroot}%{mingw32_datadir}/doc/zlib
rm -rf %{buildroot}%{mingw64_datadir}/doc/zlib
%oreon_autosplit \
  nodevel \
  opt:mingw64-zlib:%{mingw64_bindir}/libz.dll \
  opt:mingw64-zlib:%{mingw64_includedir}/zconf.h \
  opt:mingw64-zlib:%{mingw64_includedir}/zlib.h \
  opt:mingw64-zlib:%{mingw64_libdir}/libz.dll.a \
  opt:mingw64-zlib:%{mingw64_libdir}/cmake/zlib \
  opt:mingw64-zlib:%{mingw64_libdir}/pkgconfig/zlib.pc \
  opt:mingw32-zlib:/*

%check
%{mingw32_objdump} -p %{buildroot}%{mingw32_bindir}/libz.dll |
  grep -F zlibVersion
%{mingw64_objdump} -p %{buildroot}%{mingw64_bindir}/libz.dll |
  grep -F zlibVersion

%oreon_files -n mingw32-zlib
%license LICENSE

%oreon_files -n mingw64-zlib
%license LICENSE

%changelog
%autochangelog
