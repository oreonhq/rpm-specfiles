# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 154ab23b60070e8f27013c22977f1129425d67d1e8acd6e13010e617811e4cff

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global run_testsuite 1
%global mingw_build_ucrt64 1
%define enable_new_dtags 0

Name:           mingw-binutils
Version:        2.47
Release:        1%{?dist}
Summary:        Cross-compiled version of binutils for Win32 and Win64 environments

License:        GPL-3.0-or-later AND (GPL-3.0-or-later WITH Bison-exception-2.2) AND (LGPL-2.0-or-later WITH GCC-exception-2.0) AND BSD-3-Clause AND GFDL-1.3-or-later AND GPL-2.0-or-later AND LGPL-2.1-or-later AND LGPL-2.0-or-later

URL:            https://www.gnu.org/software/binutils/
Source0:        https://mirror.cs.odu.edu/gnu/binutils/binutils-%{version}.tar.xz
Source1:        https://ftp.gnu.org/gnu/binutils/binutils-%{version}.tar.xz.sig
Source2:        binutils-key.asc

Patch02: binutils-version.patch
Patch03: binutils-export-demangle.h.patch
Patch04: binutils-no-config-h-check.patch
Patch05: binutils-revert-PLT-elision.patch
Patch06: binutils-2.27-aarch64-ifunc.patch
Patch07: binutils-do-not-link-with-static-libstdc++.patch
Patch08: binutils-autoconf-version.patch
Patch09: binutils-libtool-no-rpath.patch
Patch12: binutils-fix-ar-test.patch
Patch13: binutils-aarch64-small-plt0.patch
Patch14: binutils-ld-default-z-text.patch
Patch15: binutils-remove-ld-protected-func-2-test.patch
Patch16: binutils-suppress-ld-align-tests.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  make
BuildRequires:  gcc
BuildRequires:  flex
BuildRequires:  bison
BuildRequires:  texinfo
BuildRequires:  gnupg2
BuildRequires:  zlib-devel
BuildRequires:  mingw-filesystem-base >= 152-3
BuildRequires:  mingw32-filesystem >= 152-3
BuildRequires:  mingw64-filesystem >= 152-3
BuildRequires:  ucrt64-filesystem >= 152-3
%if %{run_testsuite}
BuildRequires:  dejagnu
%endif
Provides:       bundled(libiberty)


%description
Cross compiled binutils (utilities like 'strip', 'as', 'ld') which
understand Windows executables and DLLs.

%package -n mingw-binutils-generic
Summary:        Utilities which are needed for both the Win32 and Win64 toolchains

%description -n mingw-binutils-generic
Utilities (like strip and objdump) which are needed for
both the Win32 and Win64 toolchains

%package -n mingw32-binutils
Summary:        Cross-compiled version of binutils for the Win32 environment
Requires:       mingw-binutils-generic = %{version}-%{release}

Requires:       mingw32-filesystem >= 95

%description -n mingw32-binutils
Cross compiled binutils (utilities like 'strip', 'as', 'ld') which
understand Windows executables and DLLs.

%package -n mingw64-binutils
Summary:        Cross-compiled version of binutils for the Win64 environment
Requires:       mingw-binutils-generic = %{version}-%{release}

Requires:       mingw64-filesystem >= 95

%description -n mingw64-binutils
Cross compiled binutils (utilities like 'strip', 'as', 'ld') which
understand Windows executables and DLLs.

%package -n ucrt64-binutils
Summary:        Cross-compiled version of binutils for the Win64 environment
Requires:       mingw-binutils-generic = %{version}-%{release}

Requires:       ucrt64-filesystem >= 133

%description -n ucrt64-binutils
Cross compiled binutils (utilities like 'strip', 'as', 'ld') which
understand Windows executables and DLLs.


%prep
%oreon_sha256

%oreon_gpgverify --key %{SOURCE2} --sig %{SOURCE1} --data %{SOURCE0}
%autosetup -p1 -n binutils-%{version}

sed -i -e 's/%''{release}/%{release}/g' bfd/Makefile{.am,.in}


%build
[ %{_lto_cflags}x != x ] && %{_fix_broken_configure_for_lto}


mkdir build_win32
pushd build_win32
CFLAGS="%{optflags}" \
../configure \
  --build=%_build --host=%_host \
  --target=%{mingw32_target} \
  --disable-nls \
  --disable-werror \
  --with-sysroot=%{mingw32_sysroot} \
  --prefix=%{_prefix} \
  --bindir=%{_bindir} \
  --includedir=%{_includedir} \
  --libdir=%{_libdir} \
  --mandir=%{_mandir} \
  --infodir=%{_infodir}

%make_build
popd

mkdir build_win64
pushd build_win64
CFLAGS="%{optflags}" \
../configure \
  --build=%_build --host=%_host \
  --target=%{mingw64_target} \
  --disable-nls \
  --disable-werror \
  --with-sysroot=%{mingw64_sysroot} \
  --prefix=%{_prefix} \
  --bindir=%{_bindir} \
  --includedir=%{_includedir} \
  --libdir=%{_libdir} \
  --mandir=%{_mandir} \
  --infodir=%{_infodir}

%make_build
popd

mkdir build_ucrt64
pushd build_ucrt64
CFLAGS="%{optflags}" \
../configure \
  --build=%_build --host=%_host \
  --target=%{ucrt64_target} \
  --disable-nls \
  --disable-werror \
  --with-sysroot=%{ucrt64_sysroot} \
  --prefix=%{_prefix} \
  --bindir=%{_bindir} \
  --includedir=%{_includedir} \
  --libdir=%{_libdir} \
  --mandir=%{_mandir} \
  --infodir=%{_infodir}

%make_build
popd

mkdir build_multilib
pushd build_multilib
CFLAGS="%{optflags}" \
../configure \
  --build=%_build --host=%_host \
  --target=%{mingw64_target} \
  --enable-targets=%{mingw64_target},%{mingw32_target},%{ucrt64_target} \
  --disable-nls \
  --disable-werror \
  --with-sysroot=%{mingw64_sysroot} \
  --prefix=%{_prefix} \
  --bindir=%{_bindir} \
  --includedir=%{_includedir} \
  --libdir=%{_libdir} \
  --mandir=%{_mandir} \
  --infodir=%{_infodir}

%make_build
popd


%check
%if %{run_testsuite}
pushd build_win32
  make check < /dev/null
popd

pushd build_win64
  make check < /dev/null
popd

pushd build_ucrt64
  make check < /dev/null
popd

%endif


%install
%mingw_make_install
make -C build_multilib DESTDIR=%{buildroot}/multilib install

rm -rf %{buildroot}%{_infodir}
rm -f %{buildroot}%{_libdir}/libiberty*
rm -f %{buildroot}%{_libdir}/bfd-plugins/libdep.so

mv %{buildroot}/multilib%{_bindir}/%{mingw64_strip} %{buildroot}%{_bindir}/%{mingw_strip}
mv %{buildroot}/multilib%{_bindir}/%{mingw64_objdump} %{buildroot}%{_bindir}/%{mingw_objdump}
mv %{buildroot}/multilib%{_bindir}/%{mingw64_objcopy} %{buildroot}%{_bindir}/%{mingw_objcopy}
mv %{buildroot}/multilib%{_bindir}/%{mingw64_nm} %{buildroot}%{_bindir}/%{mingw_nm}
rm -rf %{buildroot}/multilib

rm -rf %{buildroot}%{_mandir}/man1/*
%oreon_autosplit \
  nodevel \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-addr2line \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-ar \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-as \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-c++filt \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-dlltool \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-dllwrap \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-elfedit \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-gprof \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-ld \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-ld.bfd \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-nm \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-objcopy \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-objdump \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-ranlib \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-readelf \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-size \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-strings \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-strip \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-windmc \
  opt:mingw32-binutils:%{_bindir}/%{mingw32_target}-windres \
  opt:mingw32-binutils:%{_prefix}/%{mingw32_target}/bin/ar \
  opt:mingw32-binutils:%{_prefix}/%{mingw32_target}/bin/as \
  opt:mingw32-binutils:%{_prefix}/%{mingw32_target}/bin/dlltool \
  opt:mingw32-binutils:%{_prefix}/%{mingw32_target}/bin/ld \
  opt:mingw32-binutils:%{_prefix}/%{mingw32_target}/bin/ld.bfd \
  opt:mingw32-binutils:%{_prefix}/%{mingw32_target}/bin/nm \
  opt:mingw32-binutils:%{_prefix}/%{mingw32_target}/bin/objcopy \
  opt:mingw32-binutils:%{_prefix}/%{mingw32_target}/bin/objdump \
  opt:mingw32-binutils:%{_prefix}/%{mingw32_target}/bin/ranlib \
  opt:mingw32-binutils:%{_prefix}/%{mingw32_target}/bin/readelf \
  opt:mingw32-binutils:%{_prefix}/%{mingw32_target}/bin/strip \
  opt:mingw32-binutils:%{_prefix}/%{mingw32_target}/bin/windres \
  opt:mingw32-binutils:%{_prefix}/%{mingw32_target}/lib/ldscripts \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-addr2line \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-ar \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-as \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-c++filt \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-dlltool \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-dllwrap \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-elfedit \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-gprof \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-ld \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-ld.bfd \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-nm \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-objcopy \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-objdump \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-ranlib \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-readelf \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-size \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-strings \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-strip \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-windmc \
  opt:mingw64-binutils:%{_bindir}/%{mingw64_target}-windres \
  opt:mingw64-binutils:%{_prefix}/%{mingw64_target}/bin/ar \
  opt:mingw64-binutils:%{_prefix}/%{mingw64_target}/bin/as \
  opt:mingw64-binutils:%{_prefix}/%{mingw64_target}/bin/dlltool \
  opt:mingw64-binutils:%{_prefix}/%{mingw64_target}/bin/ld \
  opt:mingw64-binutils:%{_prefix}/%{mingw64_target}/bin/ld.bfd \
  opt:mingw64-binutils:%{_prefix}/%{mingw64_target}/bin/nm \
  opt:mingw64-binutils:%{_prefix}/%{mingw64_target}/bin/objcopy \
  opt:mingw64-binutils:%{_prefix}/%{mingw64_target}/bin/objdump \
  opt:mingw64-binutils:%{_prefix}/%{mingw64_target}/bin/ranlib \
  opt:mingw64-binutils:%{_prefix}/%{mingw64_target}/bin/readelf \
  opt:mingw64-binutils:%{_prefix}/%{mingw64_target}/bin/strip \
  opt:mingw64-binutils:%{_prefix}/%{mingw64_target}/bin/windres \
  opt:mingw64-binutils:%{_prefix}/%{mingw64_target}/lib/ldscripts \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-addr2line \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-ar \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-as \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-c++filt \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-dlltool \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-dllwrap \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-elfedit \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-gprof \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-ld \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-ld.bfd \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-nm \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-objcopy \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-objdump \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-ranlib \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-readelf \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-size \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-strings \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-strip \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-windmc \
  opt:ucrt64-binutils:%{_bindir}/%{ucrt64_target}-windres \
  opt:ucrt64-binutils:%{_prefix}/%{ucrt64_target}/bin/ar \
  opt:ucrt64-binutils:%{_prefix}/%{ucrt64_target}/bin/as \
  opt:ucrt64-binutils:%{_prefix}/%{ucrt64_target}/bin/dlltool \
  opt:ucrt64-binutils:%{_prefix}/%{ucrt64_target}/bin/ld \
  opt:ucrt64-binutils:%{_prefix}/%{ucrt64_target}/bin/ld.bfd \
  opt:ucrt64-binutils:%{_prefix}/%{ucrt64_target}/bin/nm \
  opt:ucrt64-binutils:%{_prefix}/%{ucrt64_target}/bin/objcopy \
  opt:ucrt64-binutils:%{_prefix}/%{ucrt64_target}/bin/objdump \
  opt:ucrt64-binutils:%{_prefix}/%{ucrt64_target}/bin/ranlib \
  opt:ucrt64-binutils:%{_prefix}/%{ucrt64_target}/bin/readelf \
  opt:ucrt64-binutils:%{_prefix}/%{ucrt64_target}/bin/strip \
  opt:ucrt64-binutils:%{_prefix}/%{ucrt64_target}/bin/windres \
  opt:ucrt64-binutils:%{_prefix}/%{ucrt64_target}/lib/ldscripts \
  opt:mingw-binutils-generic:/*


%oreon_files -n mingw-binutils-generic
%license COPYING

%oreon_files -n mingw32-binutils

%oreon_files -n mingw64-binutils

%oreon_files -n ucrt64-binutils

%changelog
%autochangelog
