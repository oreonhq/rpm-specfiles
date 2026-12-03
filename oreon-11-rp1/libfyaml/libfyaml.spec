# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2d016379a69f6cf6beaf06d12bcefe1ad1784bab28fbb41a6fa8d49d25f1bc0a

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: libfyaml
Version: 0.9.6
Release: 1%{?dist}
Summary: Complete YAML parser and emitter
License: MIT AND GPL-2.0-only AND BSD-2-Clause
URL: https://github.com/pantoniou/libfyaml
Source0: %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
Source1: LICENSE-GPL-2.0
Source2: LICENSE-BSD-2-Clause

# Backports from upstream (via Fedora)
Patch0001: 0001-utf8-Guard-against-NULL-pointer-in-fy_utf8_split_pos.patch
Patch0002: 0002-parse-Fix-UB-in-treaming_alias_collection_state.patch
Patch0003: 0003-test-Add-fuzzing-test-for-treaming_alias_collection_.patch
Patch0005: 0005-Fix-32-bit-build-by-removing-stray-parameter-to-fy_s.patch
Patch0006: 0006-Fix-C11-atomics-detection-and-buggy-macros-for-C-com.patch
Patch0007: 0007-fix-folded-scalars-emit-spurious-trailing-blank-line.patch
Patch0009: 0009-test-gate-fuzz_parser_streaming_alias_collection_sta.patch
Patch0010: 0010-vlsize-Handle-decoding-when-size_t-sizeof-uint64_t.patch

BuildRequires: oreon-rpm-macros
BuildRequires: check-devel
BuildRequires: cmake
BuildRequires: gcc
BuildRequires: libyaml-devel
BuildRequires: sed

Provides: bundled(libxxhash)

%description
A fancy 1.2 YAML and JSON parser/writer.

Fully feature complete YAML parser and emitter, supporting
the latest YAML spec and passing the full YAML testsuite.

It is designed to be very efficient, avoiding copies of data,
and has no artificial limits like the 1024 character limit for
implicit keys.

%package -n fyaml-utils
Summary: Utility tools for libfyaml
Requires: %{name}%{?_isa} = %{version}-%{release}

%description -n fyaml-utils
Utility tools for libfyaml.

%package devel
Summary: Development files for libfyaml
Requires: %{name}%{?_isa} = %{version}-%{release}
Provides: pkgconfig(libfyaml) = %{version}

%description devel
Header files and libraries for libfyaml.

%prep
%oreon_sha256
%autosetup -p1
cp %{SOURCE1} .
cp %{SOURCE2} .

%build
# 0.9 builds with cmake; the autotools build would move the soname to .so.2.
# Tests that need network are off, and the portable target keeps the
# hand-written per-arch acceleration code from raising the CPU baseline.
# The sphinx man pages need linuxdoc, which Oreon lacks, and the install step
# fails hard if sphinx-build is merely present, so never look for it.
%cmake -DENABLE_NETWORK:BOOL=OFF -DENABLE_PORTABLE_TARGET:BOOL=ON \
       -DSPHINX_EXECUTABLE:FILEPATH=OFF
%cmake_build

%install
%cmake_install

%check
%ctest

%files
%license LICENSE
%license LICENSE-GPL-2.0
%license LICENSE-BSD-2-Clause
%doc README.md
%doc AUTHORS
%{_libdir}/libfyaml.so.0
%{_libdir}/libfyaml.so.%{version}

%files -n fyaml-utils
%{_bindir}/fy-compose
%{_bindir}/fy-dump
%{_bindir}/fy-filter
%{_bindir}/fy-join
%{_bindir}/fy-testsuite
%{_bindir}/fy-tool
%{_bindir}/fy-ypath

%files devel
%{_includedir}/libfyaml.h
%{_includedir}/libfyaml/
%{_libdir}/cmake/libfyaml/
%{_libdir}/libfyaml.so
%{_libdir}/pkgconfig/libfyaml.pc

%changelog
%autochangelog
