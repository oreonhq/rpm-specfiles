# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4d6ed3b18b2069c55bab12d8ba95da6013ac0b036d8a031df8b9f39a25d05c33
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global major 140
%global toolchain clang

Name:           mozjs140
Version:        140.17.0
Release:        1%{?dist}
Summary:        SpiderMonkey JavaScript library

License:        MPL-2.0 AND Apache-2.0 AND BSD-3-Clause AND BSD-2-Clause AND MIT AND GPL-3.0-or-later
URL:            https://spidermonkey.dev/
Source0:        https://ftp.mozilla.org/pub/firefox/releases/%{version}esr/source/firefox-%{version}esr.source.tar.xz
Source1:        known_failures.txt

Patch01:        fix-soname.patch
Patch02:        copy-headers.patch
Patch03:        tests-increase-timeout.patch
Patch10:        icu_sources_data-Write-command-output-to-our-stderr.patch
Patch13:        tests-Use-native-TemporaryDirectory.patch
Patch14:        init_patch.patch
Patch20:        spidermonkey_checks_disable.patch
Patch21:        d497aa4.patch
Patch22:        014-rust-target.patch
Patch23:        015-drop-rustc-validation.patch
Patch24:        017-no-lto-readelf.patch
Patch25:        fixup-public-usage.patch
Patch26:        llvm23.patch
Patch27:        python314.patch
Patch28:        rust-lto.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  cargo
BuildRequires:  clang
BuildRequires:  clang-devel
BuildRequires:  llvm
BuildRequires:  lld
BuildRequires:  rust
BuildRequires:  rustfmt
BuildRequires:  cbindgen
BuildRequires:  m4
BuildRequires:  make
BuildRequires:  nasm
BuildRequires:  libicu-devel
BuildRequires:  perl-devel
BuildRequires:  pkgconfig(libffi)
BuildRequires:  pkgconfig(nspr)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  readline-devel
BuildRequires:  zip

%description
SpiderMonkey is the code-name for Mozilla Firefox's C++ implementation of
JavaScript. It is intended to be embedded in other applications
that provide host environments for JavaScript.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%oreon_sha256
%autosetup -n firefox-%{version} -p1

cp LICENSE js/src/
cp %{SOURCE1} js/src/

rm -rf modules/zlib
rm -rf js/src/devtools/automation/variants/
rm -rf js/src/octane/
rm -rf js/src/ctypes/libffi/

if [ -f third_party/rust/bumpalo/src/lib.rs ]; then
  chmod -x third_party/rust/bumpalo/src/lib.rs
fi

sed -i 's/icu-i18n/icu-uc &/' js/moz.configure

%build
export M4=m4
export AWK=awk
export SHELL=/usr/bin/sh
export AS=%{__cc}
export MACH_BUILD_PYTHON_NATIVE_PACKAGE_SOURCE=system
export MOZBUILD_STATE_PATH=$PWD/.mozbuild
export MOZ_OBJDIR=$PWD/objdir
export MOZ_MAKE_FLAGS=%{_smp_mflags}
export RUST_TARGET=%{_target_cpu}-unknown-linux-gnu

mkdir -p objdir
cd objdir
../mach configure \
  --prefix=%{_prefix} \
  --libdir=%{_libdir} \
  --enable-application=js \
  --disable-hardening \
  --disable-install-strip \
  --disable-strip \
  --enable-linker=lld \
  --enable-optimize \
  --enable-release \
  %{?_lto_cflags:--enable-lto=cross} \
  --with-system-icu \
  --with-system-nspr \
  --with-system-zlib \
  --enable-ctypes \
  --enable-readline \
  --enable-shared-js \
  --enable-system-ffi \
  --with-intl-api \
  --disable-tests \
  --disable-debug \
  --disable-jemalloc
../mach build --priority normal

%install
make -C objdir install DESTDIR=%{buildroot}

chmod -x %{buildroot}%{_libdir}/pkgconfig/*.pc

case `uname -m` in
  x86_64 | aarch64 | ppc64le | s390x )
    wordsize="64"
    ;;
  *)
    wordsize=""
    ;;
esac

if test -n "$wordsize"
then
  mv %{buildroot}%{_includedir}/mozjs-%{major}/js-config.h \
     %{buildroot}%{_includedir}/mozjs-%{major}/js-config-$wordsize.h

  cat >%{buildroot}%{_includedir}/mozjs-%{major}/js-config.h <<EOF
#ifndef JS_CONFIG_H_MULTILIB
#define JS_CONFIG_H_MULTILIB

#include <bits/wordsize.h>

#if __WORDSIZE == 32
# include "js-config-32.h"
#elif __WORDSIZE == 64
# include "js-config-64.h"
#else
# error "unexpected value for __WORDSIZE macro"
#endif

#endif
EOF

fi

rm %{buildroot}%{_bindir}/js%{major}-config
rm %{buildroot}%{_libdir}/libjs_static.ajs

mv %{buildroot}%{_libdir}/libmozjs-%{major}.so \
   %{buildroot}%{_libdir}/libmozjs-%{major}.so.0.0.0
ln -s libmozjs-%{major}.so.0.0.0 %{buildroot}%{_libdir}/libmozjs-%{major}.so.0
ln -s libmozjs-%{major}.so.0 %{buildroot}%{_libdir}/libmozjs-%{major}.so

chmod -x %{buildroot}%{_includedir}/mozjs-%{major}/js/ProfilingCategoryList.h
chmod -x %{buildroot}%{_includedir}/mozjs-%{major}/js-config.h

%check
pushd js/src/
%{python3} tests/jstests.py -d -s -t 2400 --exclude-file=known_failures.txt --no-progress --wpt=disabled ../../objdir/dist/bin/js%{major}
%{python3} jit-test/jit_test.py -s -t 2400 --no-progress ../../objdir/dist/bin/js%{major} basic

%files
%doc js/src/README.html
%license js/src/LICENSE
%{_libdir}/libmozjs-%{major}.so.0*

%files devel
%{_bindir}/js%{major}
%{_libdir}/libmozjs-%{major}.so
%{_libdir}/pkgconfig/*.pc
%{_includedir}/mozjs-%{major}/

%changelog
%autochangelog
