# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3c29e3e3f31b01df916fabbbf3590bb1901e6e88f96daa1891f9722a33916433
%global source42_hash b52e577badb9114d8397054aaf1b2a62a9357c50c626c4c23197f8b7aa3d606f

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
BuildRequires: oreon-rpm-macros
%global toolchain clang
%global _lto_cflags %{nil}
%define py3_shebang_fix() find %{*} -type f -print0 | xargs -0 grep -I -l -E '^#![ ]*/.*python' | while read -r f; do sed -i '1s|^#![ ]*/.*python.*|#!%{__python3}|' "$f"; done || :
%define cmake %{set_build_flags}; CFLAGS=$(echo "$CFLAGS" | sed -e 's/-Wno-complain-wrong-lang//g' -e 's/-specs=[^ ]*//g'); export CFLAGS; CXXFLAGS=$(echo "$CXXFLAGS" | sed -e 's/-Wno-complain-wrong-lang//g' -e 's/-specs=[^ ]*//g'); export CXXFLAGS; %__cmake %{!?__cmake_in_source_build:-S "%{_vpath_srcdir}"} %{!?__cmake_in_source_build:-B "%{__cmake_builddir}"} %{?_cmake_generator:-G %{_cmake_generator}} -DCMAKE_C_FLAGS_RELEASE:STRING="-DNDEBUG" -DCMAKE_CXX_FLAGS_RELEASE:STRING="-DNDEBUG" -DCMAKE_Fortran_FLAGS_RELEASE:STRING="-DNDEBUG" -DCMAKE_VERBOSE_MAKEFILE:BOOL=OFF -DCMAKE_INSTALL_DO_STRIP:BOOL=OFF -DCMAKE_INSTALL_PREFIX:PATH=%{_prefix} -DCMAKE_INSTALL_FULL_SBINDIR:PATH=%{_sbindir} -DCMAKE_INSTALL_SBINDIR:PATH=%(s=%{_sbindir}; echo ${s##*/}) -DINCLUDE_INSTALL_DIR:PATH=%{_includedir} -DLIB_INSTALL_DIR:PATH=%{_libdir} -DSYSCONF_INSTALL_DIR:PATH=%{_sysconfdir} -DSHARE_INSTALL_PREFIX:PATH=%{_datadir} %{?_cmake_lib_suffix64} %{?_cmake_shared_libs}
%global optflags %{optflags} -gz=zstd
#region globals
#region version
%global maj_ver 23
%global min_ver 1
%global patch_ver 8
#global rc_ver rc3

%bcond_with snapshot_build
%if %{with snapshot_build}
%include %{_sourcedir}/version.spec.inc
%endif
#endregion version

# LLVMgold is a BFD plugin, not specific to the (deprecated) gold linker;
# however, some of its tests do use gold, which is packaged separately
# Since LLVM 24, most tests use ld.bfd instead, and gold is no longer needed.
%if %{maj_ver} < 24
%bcond_with gold
%endif

# Enable this in order to disable a lot of features and get to clang as fast
# as possible. This is useful in order to bisect issues affecting LLVM, clang
# or LLD.
%bcond_with fastclang
%if %{with fastclang}
%define bcond_override_default_lldb 0
%define bcond_override_default_offload 0
%define bcond_override_default_mlir 1
%define bcond_override_default_flang 1
%define bcond_override_default_libclc 0
%define bcond_override_default_build_bolt 0
%define bcond_override_default_polly 0
%define bcond_override_default_pgo 0
%define bcond_override_default_libcxx 0
%define bcond_override_default_lto_build 0
%define bcond_override_default_check 0
%endif

# Build compat packages llvmN instead of main package for the current LLVM
%bcond_with compat_build
# Bundle compat libraries for a previous LLVM version, as part of llvm-libs and
%bcond_with bundle_compat_lib
%bcond_with check

%if %{with bundle_compat_lib}
%global compat_maj_ver 22
%global compat_ver %{compat_maj_ver}.1.8
%endif

# Compat builds do not include python-lit
%if %{with compat_build}
%bcond_with python_lit
%else
%bcond_without python_lit
%endif

%if %{maj_ver} >= 23
%global build_docs 0
%global build_docs_toggle OFF
%else
%global build_docs 1
%global build_docs_toggle ON
%endif

%bcond_without lldb

%ifarch ppc64le
%bcond_without offload
%else
%ifarch %{ix86}
# libomptarget is not supported on 32-bit systems.
%bcond_with offload
%else
%bcond_without offload
%endif
%endif

%bcond_without mlir
# bindings need numpy, numpy needs this flang
%bcond_with mlir_python
%if %{with mlir_python}
%global mlir_python_toggle ON
%else
%global mlir_python_toggle OFF
%endif

%ifarch riscv64
# MLIR Execution Engine doesn't quite work on riscv64, see:
# https://github.com/llvm/llvm-project/issues/162655
%global mlir_jit OFF
%else
%global mlir_jit ON
%endif

#region flang
%bcond_without flang

%if %{with flang}

# Sanity check for flang
# flang depends on mlir, clang, flang, openmp.
# Make sure those are being built.
%if %{without mlir}
%{error:flang must be built --with=mlir}
%endif

# Set Fortran build flags to nil because they contain flags that don't apply to flang.
%global build_fflags %{nil}
%endif
#endregion flang

%{lua:

-- Return the maximum number of parallel jobs a build can run based on the
-- amount of maximum memory used per process (per_proc_mem).
function print_max_procs(per_proc_mem)
    local f = io.open("/proc/meminfo", "r")
    local mem = 0
    local nproc_str = nil
    for line in f:lines() do
        _, _, mem = string.find(line, "MemTotal:%s+(%d+)%s+kB")
        if mem then
           break
        end
    end
    f:close()

    local proc_handle = io.popen("nproc")
    _, _, nproc_str = string.find(proc_handle:read("*a"), "(%d+)")
    proc_handle:close()
    local nproc = tonumber(nproc_str)
    if nproc < 1 then
        nproc = 1
    end
    local mem_mb = mem / 1024
    local cpu = math.floor(mem_mb / per_proc_mem)
    if cpu < 1 then
        cpu = 1
    end

    if cpu > nproc then
        cpu = nproc
    end
    print(cpu)
end
}


# The libcxx build condition also enables libcxxabi and libunwind.
%if %{without compat_build}
%bcond_without libcxx
%else
%bcond_with libcxx
%endif

# I've called the build condition "build_bolt" to indicate that this does not
# necessarily "use" BOLT in order to build LLVM.
%if %{without compat_build}
# BOLT only supports aarch64 and x86_64
%ifarch aarch64 x86_64
%bcond_without build_bolt
%else
%bcond_with build_bolt
%endif
%else
%bcond_with build_bolt
%endif

%if %{without compat_build}
%bcond_without polly
%else
%bcond_with polly
%endif

#region pgo
%bcond_with pgo

# Sanity checks for PGO and bootstrapping
#----------------------------------------
%if %{with pgo}
%ifarch %{ix86}
%{error:Your architecture is not allowed for PGO because it is in this list: %{ix86}}
%endif
%endif
#----------------------------------------
#endregion pgo

# Disable LTO on x86 and riscv in order to reduce memory consumption.
# Disable LTO on s390x in order to reduce LLVM build time.
%ifarch %ix86 riscv64 s390x
%bcond_with lto_build
%else
%bcond_without lto_build
%endif

# Use LLD instead of the system linker by default.
# This is required if PGO is enabled.
%bcond_without use_lld

%if %{with pgo} && %{without use_lld}
%{error:PGO requires --with=lld}
%endif

%if %{without compat_build}
%bcond_without libclc
%else
%bcond_with libclc
%endif

# Make sure that we are not building with a newer compiler than the targeted
# version. For example, if we build LLVM 19 with Clang 20, then we'd build
# LLVM libraries with Clang 20, and then the runtimes build would use the
# just-built Clang 19. Runtimes that link against LLVM libraries would then
# try to make Clang 19 perform LTO involving LLVM 20 bitcode.
%if %{with compat_build}
%global host_clang_maj_ver %{maj_ver}
%endif

%if %{defined host_clang_maj_ver}
%global __cc /usr/bin/clang-%{host_clang_maj_ver}
%global __cxx /usr/bin/clang++-%{host_clang_maj_ver}
%endif


%bcond_without libedit

%bcond_without multilib

%undefine _include_frame_pointers

# Debuginfo for LLVM static libraries is huge.
%undefine _preserve_static_debuginfo
# Also make sure find-debuginfo does not waste time on these archives.
%define _find_debuginfo_opts --no-ar-files

# Suffixless tarball name (essentially: basename -s .tar.xz llvm-project-17.0.6.src.tar.xz)
%if %{with snapshot_build}
%global src_tarball_dir llvm-project-%{llvm_snapshot_git_revision}
%global src_manpage_tarball_dir llvm_man_pages-%{llvm_snapshot_yyyymmdd}
%else
%global src_tarball_dir llvm-project-%{maj_ver}.%{min_ver}.%{patch_ver}%{?rc_ver:-%{rc_ver}}.src
%global src_manpage_tarball_dir llvm_man_pages-%{maj_ver}.%{min_ver}.%{patch_ver}%{?rc_ver:-%{rc_ver}}
%endif

# LLD uses "fast" as the algortithm for generating build-id
# values while ld.bfd uses "sha1" by default. We need to get lld
# to use the same algorithm or otherwise we end up with errors like thise one:
#
#   "build-id found in [...]/usr/lib64/llvm21/bin/llvm-debuginfod-find too small"
#
# NOTE: Originally this is only needed for PGO but it doesn't hurt to have it on all the time.
%global build_ldflags %{?build_ldflags} -Wl,--build-id=sha1

#region LLVM globals

%if %{with compat_build}
%global pkg_name_llvm llvm%{maj_ver}
%global pkg_suffix %{maj_ver}
%global exec_suffix -%{maj_ver}
%else
%global pkg_name_llvm llvm
%global pkg_suffix %{nil}
%global exec_suffix %{nil}
%endif

# Apart from compiler-rt and libcxx, everything is installed into a
# version-specific prefix. Non-compat packages add symlinks to this prefix.
%global install_prefix %{_libdir}/llvm%{maj_ver}
%global install_bindir %{install_prefix}/bin
%global install_includedir %{install_prefix}/include
%global install_libdir %{install_prefix}/%{_lib}
%global install_datadir %{install_prefix}/share
%global install_mandir %{install_prefix}/share/man
%global install_libexecdir %{install_prefix}/libexec
%global build_libdir llvm/%{_vpath_builddir}/%{_lib}
%global unprefixed_libdir %{_lib}

%global targets_to_build "all"
%global experimental_targets_to_build "AVR"

%global build_install_prefix %{buildroot}%{install_prefix}

%if %{with compat_build}
%global install_pythondir %{install_prefix}/lib/python%{python3_version}/site-packages
%else
%global install_pythondir %{python3_sitelib}/
%endif

# Lower memory usage of dwz on s390x
%global _dwz_low_mem_die_limit_s390x 1
%global _dwz_max_die_limit_s390x 1000000

%global llvm_triple %{_target_platform}

# Don't add -P to Python shebangs
# The executable Python scripts in /usr/share/opt-viewer/ import each other
%undefine _py3_shebang_P

#endregion LLVM globals

#region CLANG globals

%global pkg_name_clang clang%{pkg_suffix}

#endregion CLANG globals

#region COMPILER-RT globals

%global pkg_name_compiler_rt compiler-rt%{pkg_suffix}

# TODO(kkleine): do these optflags hurt llvm and/or clang?

# see https://sourceware.org/bugzilla/show_bug.cgi?id=25271
%global optflags %(echo %{optflags} -D_DEFAULT_SOURCE)

# see https://gcc.gnu.org/bugzilla/show_bug.cgi?id=93615
%global optflags %(echo %{optflags} -Dasm=__asm__)

# Copy CFLAGS into ASMFLAGS, so -fcf-protection is used when compiling assembly files.
# export ASMFLAGS=$CFLAGS
#endregion COMPILER-RT globals

#region openmp globals
%global pkg_name_libomp libomp%{pkg_suffix}

%global so_suffix %{maj_ver}.%{min_ver}

%if %{with snapshot_build}
%global so_suffix %{maj_ver}.%{min_ver}%{llvm_snapshot_version_suffix}
%endif

%ifarch ppc64le
%global libomp_arch ppc64
%else
%global libomp_arch %{_arch}
%endif
#endregion openmp globals

#region LLD globals
%global pkg_name_lld lld%{pkg_suffix}
#endregion LLD globals

#region LLDB globals
%global pkg_name_lldb lldb%{pkg_suffix}
#endregion LLDB globals

#region MLIR globals
%global pkg_name_mlir mlir%{pkg_suffix}
#endregion MLIR globals

#region libcxx globals
%global pkg_name_libcxx libcxx
%global pkg_name_libcxxabi libcxxabi
%global pkg_name_llvm_libunwind llvm-libunwind
#endregion libcxx globals

#region BOLT globals
%global pkg_name_bolt llvm-bolt%{pkg_suffix}
#endregion BOLT globals

#region polly globals
%global pkg_name_polly polly%{pkg_suffix}
#endregion polly globals

#region flang globals
%global pkg_name_flang flang%{pkg_suffix}
#endregion flang globals

#region libclc globals
%if %{with libclc}
%global pkg_name_libclc libclc%{pkg_suffix}
%endif
#endregion libclc globals

# We need to replace -specs files by --config files, which will be created later.

#endregion globals

#region packages
#region main package
Name:		%{pkg_name_llvm}
Version:        23.1.8
Release:        1%{?dist}
Summary:	The Low Level Virtual Machine

License:	Apache-2.0 WITH LLVM-exception OR NCSA
URL:		http://llvm.org

%if %{with snapshot_build}
Source0:        https://github.com/llvm/llvm-project/releases/download/llvmorg-%{version}/llvm-project-%{version}.src.tar.xz
%if %{build_docs} == 0
Source42:        https://github.com/llvm/llvm-project/releases/download/llvmorg-%{version}/llvm_man_pages-%{version}.tar.xz
%endif
%else
Source0:        https://github.com/llvm/llvm-project/releases/download/llvmorg-%{version}/llvm-project-%{version}.src.tar.xz
Source1:        llvm-project-23.1.8.src.tar.xz.sig
%if %{build_docs} == 0
Source42:        https://github.com/llvm/llvm-project/releases/download/llvmorg-%{version}/llvm_man_pages-%{version}.tar.xz
Source43:        llvm_man_pages-23.1.8.tar.xz.sig
%endif
%endif
Source6: release-keys.asc

%if %{without compat_build}
Source2005: macros.%{pkg_name_clang}
%endif

%if %{with bundle_compat_lib}
Source3000: https://github.com/llvm/llvm-project/releases/download/llvmorg-%{compat_ver}/llvm-project-%{compat_ver}.src.tar.xz
Source3001: https://github.com/llvm/llvm-project/releases/download/llvmorg-%{compat_ver}/llvm-project-%{compat_ver}.src.tar.xz.sig
%endif

# Sources we use to split up the main spec file in sections so that we can more
# easily see what specfile sections are touched by a patch.
%if %{with snapshot_build}
Source1000: version.spec.inc
%endif

Source1001: changelog

# We've established the habit of numbering patches the following way:
#
#   0-499: All patches that are unconditionally applied
#   1500-1599: Patches for LLVM 15
#   1600-1699: Patches for LLVM 16
#   1700-1799: Patches for LLVM 17
#   ...
#   2000-2099: Patches for LLVM 20
#
# The idea behind this is that the last range of patch numbers (e.g. 2000-2099) allow
# us to "deprecate" a patch instead of deleting it right away.
# Suppose llvm upstream in git is at version 20 and there's a patch living
# in some PR that has not been merged yet. You can copy that patch and put it
# in a line like:
#
#   Patch2011: upstream.patch
#
# As time goes by, llvm moves on to LLVM 21 and meanwhile the patch has landed.
# There's no need for you to remove the "Patch2011:" line. In fact, we encourage you
# to not remove it for some time. For compat libraries and compat packages we might
# still need this patch and so we're applying it automatically for you in those
# situations. Remember that a compat library is always at least one major version
# behind the latest packaged LLVM version.

#region CLANG patches
Patch2200:        0001-PATCH-clang-Make-funwind-tables-the-default-on-all-a.patch
Patch2300:        0001-23-PATCH-clang-Make-funwind-tables-the-default-on-all-a.patch
Patch2400:        0001-23-PATCH-clang-Make-funwind-tables-the-default-on-all-a.patch
Patch102:        0003-PATCH-clang-Don-t-install-static-libraries.patch

# Workaround a bug in ORC on ppc64le.
# More info is available here: https://reviews.llvm.org/D159115#4641826
Patch2218:        0001-21-Workaround-a-bug-in-ORC-on-ppc64le.patch
Patch2303:        0001-21-Workaround-a-bug-in-ORC-on-ppc64le.patch
Patch2402:        0001-24-Workaround-a-bug-in-ORC-on-ppc64le.patch

# With the introduction of --gcc-include-dir in the clang config file,
# this might no longer be needed.
Patch104:        0001-Driver-Give-devtoolset-path-precedence-over-Installe.patch

# Add support for riscv64 triples.
# https://github.com/llvm/llvm-project/pull/228450
Patch2202:        228450-llvm22.patch
Patch2302:        228450.patch
#endregion CLANG patches

Patch2209: https://github.com/llvm/llvm-project/commit/0b6a1ef429.patch

# s390x fix for unaligned memory access performance regressions.
Patch2210:        0001-SystemZ-Avoid-unaligned-VL-VST-s-with-memcpy-memmove.patch

# Fix a heap buffer overflow.
Patch2211:        0001-LLVM-Verifier-Fix-buffer-overflow-when-verifying-gc..patch

# Fix miscompilation.
Patch2212:        0001-SDAG-Freeze-condition-in-select-of-load-fold-208683.patch
# Fix a vector miscompilation
Patch2213:        0001-X86-Fix-EVEX-compression-for-VPMOV-2M-KMOV-with-tied.patch

#region LLD patches
Patch106:        0001-19-Always-build-shared-libs-for-LLD.patch
Patch2214:        0001-ELF-Simplify-AArch64-relocateAlloc.-NFC.patch
Patch2215:        0001-LLD-AArch64-Make-adrp-ldr-relaxation-per-symbol-all-.patch
Patch2216:        0001-lld-ELF-Concatenate-.gnu.build.attributes.-sections-.patch
#endregion LLD patches

#region polly patches
Patch107:        0001-22-polly-shared-libs.patch
#endregion polly patches

#region libclc patches
Patch2217:        207264.patch
#endregion libclc patches

Patch501:        0001-Fix-page-size-constant-on-aarch64-and-ppc64le.patch

# Fix for offload builds: The DeviceRTL libraries target device code and
# don't support the mtls-dialect flag, so we need to patch the clang driver
# to ignore it for these targets.
Patch2201:        0001-clang-Add-a-hack-to-fix-the-offload-build-with-the-m.patch

# Disable tests when the execution engine is disabled.
# https://github.com/llvm/llvm-project/pull/220741
Patch2203:        0001-mlir-Disable-some-tests-when-the-execution-engine-is.patch
Patch2301:        0001-mlir-Disable-some-tests-when-the-execution-engine-is.patch

# Fix some OpenMP tests on RISC-V.
# https://github.com/llvm/llvm-project/pull/223681
Patch2205:        0001-FIX-some-OMPT-tests-that-fail-on-RISC-V-156914.patch
Patch2305:        0001-FIX-some-OMPT-tests-that-fail-on-RISC-V-156914.patch
Patch2206:        223681.patch

# Fix an illegal zext from combined loads (rhbz#2512927)
# https://github.com/llvm/llvm-project/pull/207229
Patch2207:        0001-AggressiveInstCombine-Fix-crash-when-folding-consecu.patch

# Skip a test that should not run on riscv64.
# https://github.com/llvm/llvm-project/pull/227851
Patch2307:        227851.patch

# ompd_get_curr_parallel_handle returns unavailable outside a team.
# The test only accepted stale_handle.
Patch2308:        ompd-curr-parallel-handle-check.patch
Patch2309:        flang-rt-link-libm.patch
Patch2310:        flang-rt-install-libdir.patch


%if %{with fastclang}
# fastclang depends on overriding default conditionals via
# bcond_override_default which is only available on RPM 4.20 and newer.
# More info:
# https://rpm-software-management.github.io/rpm/manual/conditionalbuilds.html#overriding-defaults
BuildRequires:	rpm >= 4.20
%endif
%if %{defined gts_version}
# Required for 64-bit atomics on i686.
BuildRequires: gcc-toolset-%{gts_version}-libatomic-devel
BuildRequires: gcc-toolset-%{gts_version}-gcc-c++
%endif
BuildRequires:	gcc
BuildRequires:	gcc-c++
%if %{defined host_clang_maj_ver}
BuildRequires:	clang(major) = %{host_clang_maj_ver}
%else
BuildRequires:	clang
%endif
BuildRequires:	cmake
BuildRequires:	chrpath
BuildRequires:	ninja-build
BuildRequires:	zlib-devel
BuildRequires:	libzstd-devel
BuildRequires:	libffi-devel
BuildRequires:	ncurses-devel

%if %{with pgo}
%if %{defined host_clang_maj_ver}
BuildRequires:	lld(major) = %{host_clang_maj_ver}
BuildRequires:	compiler-rt(major) = %{host_clang_maj_ver}
BuildRequires:	llvm(major) = %{host_clang_maj_ver}
%else
BuildRequires:	lld
BuildRequires:	compiler-rt
BuildRequires:	llvm
%endif

%else
%if %{with use_lld}
BuildRequires:	lld
%endif
%endif

%if %{build_docs}
# python3.12-sphinx, and we are only using it as a binary anyway.
BuildRequires:	python3-sphinx
%endif
%bcond_with psutil
%if %{with psutil}
BuildRequires: python%{python3_pkgversion}-psutil
%endif
# Needed for %%multilib_fix_c_header
%if %{with multilib}
BuildRequires:	multilib-rpm-config
%endif
# for LLVMgold BFD plugin, gold is optionally used in tests
BuildRequires:	binutils-devel
%if %{with gold}
BuildRequires:	binutils-gold
%endif
%if %{with libedit}
# LLVM's LineEditor library will use libedit if it is available.
BuildRequires:	libedit-devel
%endif
# We need python3-devel for %%py3_shebang_fix
BuildRequires:	python%{python3_pkgversion}-devel
BuildRequires:	python%{python3_pkgversion}-packaging

# For gpg source verification
BuildRequires:	gnupg2

BuildRequires:	swig
BuildRequires:	libxml2-devel

# For clang-offload-packager
BuildRequires: elfutils-libelf-devel
BuildRequires: gdb
BuildRequires: libffi-devel

# For scan-build
BuildRequires: perl-interpreter
BuildRequires:	perl-generators

%global _emacs_sitestartdir %{_datadir}/emacs/site-lisp/site-start.d

BuildRequires:	libatomic

# scan-build uses these perl modules so they need to be installed in order
# to run the tests.
BuildRequires: perl(Digest::MD5)
BuildRequires: perl(File::Copy)
BuildRequires: perl(File::Find)
BuildRequires: perl(File::Path)
BuildRequires: perl(File::Temp)
BuildRequires: perl(FindBin)
BuildRequires: perl(Hash::Util)
BuildRequires: perl(lib)
BuildRequires: perl(Term::ANSIColor)
BuildRequires: perl(Text::ParseWords)
BuildRequires: perl(Sys::Hostname)

%if %{with mlir_python}
BuildRequires: python%{python3_pkgversion}-numpy
BuildRequires: python%{python3_pkgversion}-pybind11
BuildRequires: python%{python3_pkgversion}-pyyaml
BuildRequires: python%{python3_pkgversion}-nanobind-devel
%endif

# This is required because we need "ps" when running LLDB tests
BuildRequires: procps-ng

Requires:	%{pkg_name_llvm}-libs%{?_isa} = %{version}-%{release}

Provides:	llvm(major) = %{maj_ver}

%description
LLVM is a compiler infrastructure designed for compile-time, link-time,
runtime, and idle-time optimization of programs from arbitrary programming
languages. The compiler infrastructure includes mirror sets of programming
tools as well as libraries with equivalent functionality.
#endregion main package

#region LLVM lit package
%if %{with python_lit}
%package -n python%{python3_pkgversion}-lit
Summary: LLVM lit test runner for Python 3

BuildArch: noarch
Recommends: python%{python3_pkgversion}-psutil

%description -n python%{python3_pkgversion}-lit
lit is a tool used by the LLVM project for executing its test suites.
%endif
#endregion LLVM lit package

#region LLVM packages

%package -n %{pkg_name_llvm}-filesystem
Summary: Filesystem package that owns the versioned llvm prefix
# Was renamed immediately after introduction.
Obsoletes: %{pkg_name_llvm}-resource-filesystem < 20
%if %{with compat_build}
Conflicts: llvm-filesystem < %{maj_ver}.99
%endif

%description -n %{pkg_name_llvm}-filesystem
This packages owns the versioned llvm prefix directory: $libdir/llvm$version

%package -n %{pkg_name_llvm}-devel
Summary:	Libraries and header files for LLVM
Requires:	%{pkg_name_llvm}%{?_isa} = %{version}-%{release}
Requires:	%{pkg_name_llvm}-libs%{?_isa} = %{version}-%{release}
# The installed LLVM cmake files will add -ledit to the linker flags for any
# app that requires the libLLVMLineEditor, so we need to make sure
# libedit-devel is available.
%if %{with libedit}
Requires:	libedit-devel
%endif
Requires:	libzstd-devel
# The installed cmake files reference binaries from llvm-test, llvm-static, and
# llvm-gtest.  We tried in the past to split the cmake exports for these binaries
# out into separate files, so that llvm-devel would not need to Require these packages,
# but this caused bugs (rhbz#1773678) and forced us to carry two non-upstream
# patches.
Requires:	%{pkg_name_llvm}-static%{?_isa} = %{version}-%{release}
Requires:	%{pkg_name_llvm}-test%{?_isa} = %{version}-%{release}
Requires:	%{pkg_name_llvm}-googletest%{?_isa} = %{version}-%{release}


Requires(post):	alternatives
Requires(postun):	alternatives

Provides:	llvm-devel(major) = %{maj_ver}

%description -n %{pkg_name_llvm}-devel
This package contains library and header files needed to develop new native
programs that use the LLVM infrastructure.

%package -n %{pkg_name_llvm}-doc
Summary:	Documentation for LLVM
BuildArch:	noarch
Requires:	%{pkg_name_llvm} = %{version}-%{release}

%description -n %{pkg_name_llvm}-doc
Documentation for the LLVM compiler infrastructure.

%package -n %{pkg_name_llvm}-libs
Summary:	LLVM shared libraries
Requires:	%{pkg_name_llvm}-filesystem%{?_isa} = %{version}-%{release}

%description -n %{pkg_name_llvm}-libs
Shared libraries for the LLVM compiler infrastructure.

%package -n %{pkg_name_llvm}-static
Summary:	LLVM static libraries
Requires:	%{pkg_name_llvm}-filesystem%{?_isa} = %{version}-%{release}
Conflicts:	%{pkg_name_llvm}-devel < 8

Provides:	llvm-static(major) = %{maj_ver}

%description -n %{pkg_name_llvm}-static
Static libraries for the LLVM compiler infrastructure.

%package -n %{pkg_name_llvm}-cmake-utils
Summary: CMake utilities shared across LLVM subprojects
Requires: %{pkg_name_llvm}-filesystem%{?_isa} = %{version}-%{release}

%description -n %{pkg_name_llvm}-cmake-utils
CMake utilities shared across LLVM subprojects.
This is for internal use by LLVM packages only.

%package -n %{pkg_name_llvm}-test
Summary:	LLVM regression tests
Requires:	%{pkg_name_llvm}%{?_isa} = %{version}-%{release}
Requires:	%{pkg_name_llvm}-libs%{?_isa} = %{version}-%{release}

Provides:	llvm-test(major) = %{maj_ver}

%description -n %{pkg_name_llvm}-test
LLVM regression tests.

%package -n %{pkg_name_llvm}-googletest
Requires: %{pkg_name_llvm}-filesystem%{?_isa} = %{version}-%{release}
Summary: LLVM's modified googletest sources

%description -n %{pkg_name_llvm}-googletest
LLVM's modified googletest sources.

%if %{with snapshot_build}
%package -n %{pkg_name_llvm}-build-stats
Summary: Statistics for the RPM build

%description -n %{pkg_name_llvm}-build-stats
Statistics for the RPM build. Only available in snapshot builds.
%endif

#endregion LLVM packages

#region CLANG packages

%package -n %{pkg_name_clang}
Summary:	A C language family front-end for LLVM

Requires:	%{pkg_name_clang}-libs%{?_isa} = %{version}-%{release}

Requires:	libstdc++-devel
Requires:	gcc-c++
Requires:	%{pkg_name_lld}%{?_isa} = %{version}-%{release}
Requires:	%{pkg_name_compiler_rt}%{?_isa} = %{version}-%{release}

Provides:	clang(major) = %{maj_ver}

Conflicts:	compiler-rt < 11.0.0

%description -n %{pkg_name_clang}
clang: noun
    1. A loud, resonant, metallic sound.
    2. The strident call of a crane or goose.
    3. C-language family front-end toolkit.

The goal of the Clang project is to create a new C, C++, Objective C
and Objective C++ front-end for the LLVM compiler. Its tools are built
as libraries and designed to be loosely-coupled and extensible.

Install compiler-rt if you want the Blocks C language extension or to
enable sanitization and profiling options when building, and
libomp-devel to enable -fopenmp.

%package -n %{pkg_name_clang}-libs
Summary: Runtime library for clang
Requires: %{pkg_name_clang}-resource-filesystem%{?_isa} = %{version}-%{release}
%if %{defined gts_version}
Requires: gcc-toolset-%{gts_version}-gcc-c++
%endif
Recommends: %{pkg_name_compiler_rt}%{?_isa} = %{version}-%{release}
Requires: %{pkg_name_llvm}-libs = %{version}-%{release}
# atomic support is not part of compiler-rt
%if %{defined gts_version}
Recommends: gcc-toolset-%{gts_version}-libatomic-devel
%else
Recommends: libatomic%{?_isa}
%endif
# libomp-devel is required, so clang can find the omp.h header when compiling
# with -fopenmp.
Recommends: %{pkg_name_libomp}-devel%{_isa} = %{version}-%{release}
Recommends: %{pkg_name_libomp}%{_isa} = %{version}-%{release}

%description -n %{pkg_name_clang}-libs
Runtime library for clang.

%package -n %{pkg_name_clang}-devel
Summary: Development header files for clang
Requires: %{pkg_name_clang}-libs = %{version}-%{release}
Requires: %{pkg_name_clang}%{?_isa} = %{version}-%{release}
# The clang CMake files reference tools from clang-tools-extra.
Requires: %{pkg_name_clang}-tools-extra%{?_isa} = %{version}-%{release}
# The clang cmake package depends on the LLVM cmake package.
Requires: %{pkg_name_llvm}-devel%{?_isa} = %{version}-%{release}
Provides: clang-devel(major) = %{maj_ver}
# For the clangd language server contained in this subpackage,
# add a Provides so users can just run "dnf install clangd."
# This Provides is only present in the primary, unversioned clang package.
# Users who want the compat versions can install them using the full name.
%if %{without compat_build}
Provides: clangd = %{version}-%{release}
%endif

%description -n %{pkg_name_clang}-devel
Development header files for clang.

%package -n %{pkg_name_clang}-resource-filesystem
Summary: Filesystem package that owns the clang resource directory
Provides: clang-resource-filesystem(major) = %{maj_ver}
%if %{with compat_build}
Conflicts: clang-resource-filesystem < %{maj_ver}.99
%endif

%description -n %{pkg_name_clang}-resource-filesystem
This package owns the clang resouce directory: $libdir/clang/$version/

%package -n %{pkg_name_clang}-analyzer
Summary:	A source code analysis framework
License:	Apache-2.0 WITH LLVM-exception OR NCSA OR MIT
Requires:	%{pkg_name_clang} = %{version}-%{release}

%description -n %{pkg_name_clang}-analyzer
The Clang Static Analyzer consists of both a source code analysis
framework and a standalone tool that finds bugs in C and Objective-C
programs. The standalone tool is invoked from the command-line, and is
intended to run in tandem with a build of a project or code base.

%package -n %{pkg_name_clang}-tools-extra
Summary:	Extra tools for clang
Requires:	%{pkg_name_clang}-libs%{?_isa} = %{version}-%{release}
Requires:	emacs-filesystem

%description -n %{pkg_name_clang}-tools-extra
A set of extra tools built using Clang's tooling API.

%package -n %{pkg_name_clang}-tools-extra-devel
Summary: Development header files for clang tools
Requires: %{pkg_name_clang}-tools-extra = %{version}-%{release}

%description -n %{pkg_name_clang}-tools-extra-devel
Development header files for clang tools.

# Put git-clang-format in its own package, because it Requires git
# and we don't want to force users to install all those dependenices if they
# just want clang.
%package -n git-clang-format%{pkg_suffix}
Summary:	Integration of clang-format for git
Requires:	%{pkg_name_clang}-tools-extra = %{version}-%{release}
Requires:	git-core
Requires:	python%{python3_pkgversion}

%description -n git-clang-format%{pkg_suffix}
clang-format integration for git.

%package -n python%{python3_pkgversion}-%{pkg_name_clang}
Summary:       Python3 bindings for clang
Requires:      %{pkg_name_clang}-devel%{?_isa} = %{version}-%{release}
%if "%{?python3_version}" != ""
Requires:      python(abi) = %{python3_version}
%endif
Provides:      python%{python3_pkgversion}-clang(major) = %{maj_ver}
%description -n python%{python3_pkgversion}-%{pkg_name_clang}
Python3 bindings for clang.

#endregion CLANG packages

#region COMPILER-RT packages

%package -n %{pkg_name_compiler_rt}
Summary:	LLVM "compiler-rt" runtime libraries

License:	Apache-2.0 WITH LLVM-exception OR NCSA OR MIT

Requires: %{pkg_name_clang}-resource-filesystem%{?_isa} = %{version}-%{release}
Provides: compiler-rt(major) = %{maj_ver}

%description -n %{pkg_name_compiler_rt}
The compiler-rt project is a part of the LLVM project. It provides
implementation of the low-level target-specific hooks required by
code generation, sanitizer runtimes and profiling library for code
instrumentation, and Blocks C language extension.

#endregion COMPILER-RT packages

#region OPENMP packages

%package -n %{pkg_name_libomp}
Summary: OpenMP runtime for clang

URL: http://openmp.llvm.org

Requires: %{pkg_name_llvm}-libs%{?_isa} = %{version}-%{release}
Requires: elfutils-libelf%{?_isa}

Provides: libomp(major) = %{maj_ver}

%description -n %{pkg_name_libomp}
OpenMP runtime for clang.

%package  -n %{pkg_name_libomp}-devel
Summary: OpenMP header files

URL: http://openmp.llvm.org

Requires: %{pkg_name_libomp}%{?_isa} = %{version}-%{release}
Requires: %{pkg_name_clang}-resource-filesystem%{?_isa} = %{version}-%{release}

Provides: libomp-devel(major) = %{maj_ver}

%description  -n %{pkg_name_libomp}-devel
OpenMP header files.
URL: http://openmp.llvm.org

#endregion OPENMP packages

#region LLD packages

%package -n %{pkg_name_lld}
Summary:	The LLVM Linker

Requires(post): alternatives
Requires(preun): alternatives

Requires: %{pkg_name_lld}-libs = %{version}-%{release}
Provides: lld(major) = %{maj_ver}

%description -n %{pkg_name_lld}
The LLVM project linker.

%package -n %{pkg_name_lld}-devel
Summary:	Libraries and header files for LLD
Requires: %{pkg_name_lld}-libs%{?_isa} = %{version}-%{release}
%if %{without compat_build}
# lld tools are referenced in the cmake files, so we need to add lld as a
# dependency.
Requires: %{pkg_name_lld}%{?_isa} = %{version}-%{release}
%endif
Provides: lld-devel(major) = %{maj_ver}

%description -n %{pkg_name_lld}-devel
This package contains library and header files needed to develop new native
programs that use the LLD infrastructure.

%package -n %{pkg_name_lld}-libs
Summary:	LLD shared libraries

Requires:	%{pkg_name_llvm}-libs%{?_isa} = %{version}-%{release}

%description -n %{pkg_name_lld}-libs
Shared libraries for LLD.

#endregion LLD packages

#region Toolset package
#endregion Toolset package

#region LLDB packages
%if %{with lldb}
%package -n %{pkg_name_lldb}
Summary:	Next generation high-performance debugger
License:	Apache-2.0 WITH LLVM-exception OR NCSA
URL:		http://lldb.llvm.org/

Requires:	%{pkg_name_clang}-libs%{?_isa} = %{version}-%{release}
Recommends: yama-ptrace-enable
%if %{without compat_build}
Requires:	python%{python3_pkgversion}-lldb
%endif

%description -n %{pkg_name_lldb}
LLDB is a next generation, high-performance debugger. It is built as a set
of reusable components which highly leverage existing libraries in the
larger LLVM Project, such as the Clang expression parser and LLVM
disassembler.

%package -n %{pkg_name_lldb}-devel
Summary:	Development header files for LLDB
Requires:	%{pkg_name_lldb}%{?_isa} = %{version}-%{release}

%description -n %{pkg_name_lldb}-devel
The package contains header files for the LLDB debugger.

%if %{without compat_build}
%package -n python%{python3_pkgversion}-lldb
Summary:	Python module for LLDB

Requires:	%{pkg_name_lldb}%{?_isa} = %{version}-%{release}


%description -n python%{python3_pkgversion}-lldb
The package contains the LLDB Python module.
%endif
%endif
#endregion LLDB packages

#region MLIR packages
%if %{with mlir}
%package -n %{pkg_name_mlir}
Summary:	Multi-Level Intermediate Representation Overview
License:	Apache-2.0 WITH LLVM-exception
URL:		http://mlir.llvm.org
Requires: %{pkg_name_llvm}-libs = %{version}-%{release}

%description -n %{pkg_name_mlir}
The MLIR project is a novel approach to building reusable and extensible
compiler infrastructure. MLIR aims to address software fragmentation,
improve compilation for heterogeneous hardware, significantly reduce
the cost of building domain specific compilers, and aid in connecting
existing compilers together.

%package -n %{pkg_name_mlir}-static
Summary:	MLIR static files
Requires:	%{pkg_name_mlir}%{?_isa} = %{version}-%{release}

%description -n %{pkg_name_mlir}-static
MLIR static files.

%package -n %{pkg_name_mlir}-devel
Summary:	MLIR development files
Requires: %{pkg_name_mlir}%{?_isa} = %{version}-%{release}
Requires: %{pkg_name_mlir}-static%{?_isa} = %{version}-%{release}

%description -n %{pkg_name_mlir}-devel
MLIR development files.

%if %{with mlir_python}
%package -n python%{python3_pkgversion}-mlir
Summary:	MLIR python bindings

Requires: python%{python3_pkgversion}
Requires: python%{python3_pkgversion}-numpy
# Explicit dependency on llvm-libs to satisfy rpmdeps check.
Requires: %{pkg_name_llvm}-libs%{?_isa} = %{version}-%{release}

%description -n python%{python3_pkgversion}-mlir
MLIR python bindings.
%endif
%endif
#endregion MLIR packages

#region libcxx packages
%if %{with libcxx}
%package -n %{pkg_name_libcxx}
Summary:	C++ standard library targeting C++11
License:	Apache-2.0 WITH LLVM-exception OR MIT OR NCSA
URL:		http://libcxx.llvm.org/

Requires: %{pkg_name_libcxxabi}%{?_isa} = %{version}-%{release}

%description -n %{pkg_name_libcxx}
libc++ is a new implementation of the C++ standard library, targeting C++11 and above.


%package -n %{pkg_name_libcxx}-devel
Summary:	Headers and libraries for %{pkg_name_libcxx} devel
Requires:	%{pkg_name_libcxx}%{?_isa} = %{version}-%{release}
Requires:	%{pkg_name_libcxxabi}-devel

%description -n %{pkg_name_libcxx}-devel
Headers and libraries for %{pkg_name_libcxx} devel.

%package -n %{pkg_name_libcxx}-static
Summary:	Static libraries for %{pkg_name_libcxx}

%description -n %{pkg_name_libcxx}-static
Static libraries for %{pkg_name_libcxx}.

%package -n %{pkg_name_libcxxabi}
Summary:	Low level support for a standard C++ library

%description -n %{pkg_name_libcxxabi}
libcxxabi provides low level support for a standard C++ library.

%package -n %{pkg_name_libcxx}abi-devel
Summary:	Headers and libraries for %{pkg_name_libcxxabi} devel
Requires:	%{pkg_name_libcxxabi}%{?_isa} = %{version}-%{release}

%description -n %{pkg_name_libcxxabi}-devel
Headers and libraries for %{pkg_name_libcxxabi} devel.

%package -n %{pkg_name_libcxxabi}-static
Summary:	Static libraries for %{pkg_name_libcxxabi}

%description -n %{pkg_name_libcxxabi}-static
Static libraries for %{pkg_name_libcxxabi}.

%package -n %{pkg_name_llvm_libunwind}
Summary:    LLVM libunwind

%description -n %{pkg_name_llvm_libunwind}

LLVM libunwind is an implementation of the interface defined by the HP libunwind
project. It was contributed Apple as a way to enable clang++ to port to
platforms that do not have a system unwinder. It is intended to be a small and
fast implementation of the ABI, leaving off some features of HP's libunwind
that never materialized (e.g. remote unwinding).

%package -n %{pkg_name_llvm_libunwind}-devel
Summary:    LLVM libunwind development files
Provides:   %{pkg_name_llvm_libunwind}(major) = %{maj_ver}
Requires:   %{pkg_name_llvm_libunwind}%{?_isa} = %{version}-%{release}

%description -n %{pkg_name_llvm_libunwind}-devel
Unversioned shared library for LLVM libunwind

%package -n %{pkg_name_llvm_libunwind}-static
Summary: Static library for LLVM libunwind

%description -n %{pkg_name_llvm_libunwind}-static
Static library for LLVM libunwind.

%endif
#endregion libcxx packages

#region BOLT packages
%if %{with build_bolt}
%package -n %{pkg_name_bolt}
Summary:	A post-link optimizer developed to speed up large applications
License:	Apache-2.0 WITH LLVM-exception
URL:		https://github.com/llvm/llvm-project/tree/main/bolt
Requires:	%{pkg_name_llvm}-filesystem%{?_isa} = %{version}-%{release}

# As hinted by bolt documentation
Recommends:     gperftools-devel

%description -n %{pkg_name_bolt}

BOLT is a post-link optimizer developed to speed up large applications.
It achieves the improvements by optimizing application's code layout based on
execution profile gathered by sampling profiler, such as Linux `perf` tool.
%endif
#endregion BOLT packages

#region polly packages
%if %{with polly}
%package -n %{pkg_name_polly}
Summary:	LLVM Framework for High-Level Loop and Data-Locality Optimizations
License:	Apache-2.0 WITH LLVM-exception
URL:	http://polly.llvm.org
Requires: %{pkg_name_llvm}-libs = %{version}-%{release}

# We no longer ship polly-doc.
Obsoletes: %{pkg_name_polly}-doc < 20

%description -n %{pkg_name_polly}

Polly is a high-level loop and data-locality optimizer and optimization
infrastructure for LLVM. It uses an abstract mathematical representation based
on integer polyhedron to analyze and optimize the memory access pattern of a
program.

%package -n %{pkg_name_polly}-devel
Summary: Polly header files
Requires: %{pkg_name_polly} = %{version}-%{release}

%description  -n %{pkg_name_polly}-devel
Polly header files.
%endif
#endregion polly packages

#region flang packages
%if %{with flang}
%package -n %{pkg_name_flang}
Summary: a Fortran language front-end designed for integration with LLVM
Requires: %{pkg_name_flang}-runtime%{?_isa} = %{version}-%{release}
# flang installs headers in the clang resource directory
Requires: %{pkg_name_clang}-resource-filesystem%{?_isa} = %{version}-%{release}
# Explicit dependencies on llvm-libs/clang-libs/mlir to satisfy rpmdeps check.
Requires: %{pkg_name_llvm}-libs%{?_isa} = %{version}-%{release}
Requires: %{pkg_name_clang}-libs%{?_isa} = %{version}-%{release}
Requires: %{pkg_name_mlir}%{?_isa} = %{version}-%{release}
# flang implicitly calls ld.bfd when linking and depends on the gcc runtime objects.
Requires: binutils
Requires: gcc
# While flang itself does not require libgcc, most programs compiled by flang
# will need libgcc.
Requires: libgcc
# Up to version 17.0.6-1, flang used to provide a flang-devel package.
# This changed in 17.0.6-2 and all development-related files are now
# distributed in the main flang package.
Obsoletes: %{pkg_name_flang}-devel < 17.0.6-2

# We no longer ship flang-doc.
Obsoletes: %{pkg_name_flang}-doc < 22

License: Apache-2.0 WITH LLVM-exception
URL:     https://flang.llvm.org

%description -n %{pkg_name_flang}

Flang is a ground-up implementation of a Fortran front end written in modern
C++.

%package -n %{pkg_name_flang}-runtime
Summary: Flang runtime libraries
Conflicts: %{pkg_name_flang} < 17.0.6-2

%description -n %{pkg_name_flang}-runtime
Flang runtime libraries.

%endif
#endregion flang packages

#region libclc packages
%if %{with libclc}
%package -n %{pkg_name_libclc}
Summary: An open source implementation of the OpenCL 1.1 library requirements

License: Apache-2.0 WITH LLVM-exception OR NCSA OR MIT
URL: https://libclc.llvm.org
Obsoletes: %{pkg_name_libclc}-devel < 23

%description -n %{pkg_name_libclc}
libclc is an open source, BSD licensed implementation of the library
requirements of the OpenCL C programming language, as specified by the
OpenCL 1.1 Specification. The following sections of the specification
impose library requirements:

  * 6.1: Supported Data Types
  * 6.2.3: Explicit Conversions
  * 6.2.4.2: Reinterpreting Types Using as_type() and as_typen()
  * 6.9: Preprocessor Directives and Macros
  * 6.11: Built-in Functionsj
  * 9.3: Double Precision Floating-Point
  * 9.4: 64-bit Atomics
  * 9.5: Writing to 3D image memory objects
  * 9.6: Half Precision Floating-Point

libclc is intended to be used with the Clang compiler's OpenCL frontend.

libclc is designed to be portable and extensible. To this end, it provides
generic implementations of most library requirements, allowing the target
to override the generic implementation at the granularity of individual
functions.

libclc currently only supports the PTX target, but support for more
targets is welcome.

%package        -n %{pkg_name_libclc}-spirv
Summary:        Spirv subset of %{name}

%description    -n %{pkg_name_libclc}-spirv
The %{pkg_name_libclc}-spirv package contains the spirv32-unknown-unknown/libclc.spv and
spirv64-unknown-unknown/libclc.spv files only, which are the subset required for upstream
Mesa OpenCL support with RustiCL.

%endif
#endregion libclc packages
#endregion packages

#region prep
%prep
%oreon_sha256
echo '%{source42_hash}  %{SOURCE42}' | sha256sum -c -

%if %{without snapshot_build}
# llvm
%oreon_gpgverify --key %{SOURCE6} --sig %{SOURCE1} --data %{SOURCE0}

%if %{build_docs} == 0
%oreon_gpgverify --key %{SOURCE6} --sig %{SOURCE43} --data %{SOURCE42}
%endif
%endif

%if %{with bundle_compat_lib}
%oreon_gpgverify --key %{SOURCE6} --sig %{SOURCE3001} --data %{SOURCE3000}
%setup -T -q -b 3000 -n llvm-project-%{compat_ver}.src

# Apply all patches with number < 500 (unconditionally)
# See https://rpm-software-management.github.io/rpm/manual/autosetup.html
%autopatch -M499 -p1

# automatically apply patches based on LLVM version
%autopatch -m%{compat_maj_ver}00 -M%{compat_maj_ver}99 -p1

%endif

# Unpack the man pages first
%if %{build_docs} == 0
%autosetup -N -T -b 42 -n %{src_manpage_tarball_dir}
%endif

# -T     : Do Not Perform Default Archive Unpacking (without this, the <n>th source would be unpacked twice)
# -b <n> : Unpack The nth Sources Before Changing Directory
# -n     : Set Name of Build Directory
#
# see http://ftp.rpm.org/max-rpm/s1-rpm-inside-macros.html
%autosetup -N -T -b 0 -n %{src_tarball_dir}

# Apply all patches with number < 500 (unconditionally)
# See https://rpm-software-management.github.io/rpm/manual/autosetup.html
%autopatch -M499 -p1

# automatically apply patches based on LLVM version
%autopatch -m%{maj_ver}00 -M%{maj_ver}99 -p1

# debuginfo records cxxabi.h under libcxx/include. the header is in libcxxabi.
ln -s ../../libcxxabi/include/cxxabi.h libcxx/include/cxxabi.h
ln -s ../../libcxxabi/include/__cxxabi_config.h libcxx/include/__cxxabi_config.h

#region LLVM preparation

%py3_shebang_fix llvm/tools/opt-viewer/*.py

#endregion LLVM preparation

#region CLANG preparation

%py3_shebang_fix clang-tools-extra/clang-tidy/tool/ clang-tools-extra/clang-include-fixer/find-all-symbols/tool/run-find-all-symbols.py

%py3_shebang_fix clang/tools/clang-format/ clang/tools/clang-format/git-clang-format clang/utils/hmaptool/hmaptool clang/tools/scan-view/bin/scan-view clang/tools/scan-view/share/Reporter.py clang/tools/scan-view/share/startfile.py clang/tools/scan-build-py/bin/* clang/tools/scan-build-py/libexec/*

#endregion CLANG preparation

#region COMPILER-RT preparation

%py3_shebang_fix compiler-rt/lib/hwasan/scripts/hwasan_symbolize

#endregion COMPILER-RT preparation

#region lldb preparation
%if %{build_docs}
# Compat builds don't build python bindings, but should still build man pages.
%if %{with compat_build}
sed -i 's/LLDB_ENABLE_PYTHON/TRUE/' lldb/docs/CMakeLists.txt
%endif
%endif
#endregion

#region libcxx preparation
%if %{with libcxx}
%py3_shebang_fix libcxx/utils/
%endif
#endregion libcxx preparation

#endregion prep

#region python buildrequires
%if %{with python_lit}
%generate_buildrequires

cd llvm/utils/lit
%pyproject_buildrequires
%endif
#endregion python buildrequires

#region build
%build
# TODO(kkleine): In clang we had this %ifarch s390 s390x aarch64 %ix86 ppc64le
# Decrease debuginfo verbosity to reduce memory consumption during final library linking.
%global reduce_debuginfo 0
%ifarch %ix86 riscv64
%global reduce_debuginfo 1
%endif
%if %{with fastclang}
%global reduce_debuginfo 1
%endif

%if %reduce_debuginfo == 1
# Decrease debuginfo verbosity to reduce memory consumption during final library linking
%global optflags %(echo %{optflags} | sed 's/-g /-g1 /')
%endif

%global optflags %(echo %{optflags} | sed -E -e 's/(^| )-flto(=[^ ]*)?//g' -e 's/(^| )-ffat-lto-objects//g')
%global build_ldflags %(echo %{build_ldflags} | sed -E -e 's/(^| )-flto(=[^ ]*)?//g' -e 's/(^| )-ffat-lto-objects//g')

%global projects clang;clang-tools-extra;lld
%global runtimes compiler-rt;openmp

%global runtime_targets default

%if %{with lldb}
%global projects %{projects};lldb
%endif

%if %{with mlir}
%global projects %{projects};mlir
%endif

%if %{with build_bolt}
%global projects %{projects};bolt
%endif

%if %{with polly}
%global projects %{projects};polly
%endif

%if %{with flang}
%global projects %{projects};flang
%global runtimes %{runtimes};flang-rt
%endif

%if %{with libcxx}
%global runtimes %{runtimes};libcxx;libcxxabi;libunwind
%endif

%if %{with offload}
%global runtimes %{runtimes};offload
%global runtime_targets %{runtime_targets};amdgcn-amd-amdhsa
%endif

%if %{with libclc} || %{with offload}
%global runtime_targets %{runtime_targets};nvptx64-nvidia-cuda
%endif

%if %{with libclc}
%global runtime_targets %{runtime_targets};spirv32-unknown-unknown;spirv64-unknown-unknown;amdgcn-amd-amdhsa-llvm
%endif

%global gcc_triple --gcc-triple=%{_target_cpu}-redhat-linux

%global cfg_file_content %{gcc_triple}
%global cfg_file_content_flang %{gcc_triple}

%ifarch ppc64le
%global cfg_file_content %{cfg_file_content} -mcpu=power8 -mtune=power8
%endif

%ifarch s390x
%global cfg_file_content %{cfg_file_content} -march=z15 -mtune=z17
%endif

%ifarch x86_64
%global cfg_file_content %{cfg_file_content} -march=x86-64
%endif

%if %{defined gts_version}
%global cfg_file_content %{cfg_file_content} --gcc-install-dir=/opt/rh/gcc-toolset-%{gts_version}/root/%{_exec_prefix}/lib/gcc/%{_target_cpu}-redhat-linux/%{gts_version}
%endif


# Copy CFLAGS into ASMFLAGS, so -fcf-protection is used when compiling assembly files.
export ASMFLAGS="%{build_cflags}"

# pie on by default, same as gcc --enable-default-pie

# Disable dwz because it takes a huge amount of time to decide not to
# optimize things.
%define _find_debuginfo_dwz_opts %{nil}

cd llvm

OREON_NINJA_FILTER="$RPM_BUILD_DIR/oreon-ninja-filter.awk"
cat > "$OREON_NINJA_FILTER" <<'OREON_AWK'
BEGIN { keep = 0; nbuf = 0 }
function dumpbuf() {
  print lastcmd
  for (i = 0; i < nbuf; i++) print buf[i]
  nbuf = 0
}
/^\[[0-9]+\/[0-9]+\]/ {
  nbuf = 0
  lastcmd = $0
  if (match($0, /^\[([0-9]+)\/([0-9]+)\]/, m) && (m[1] % 50 == 0 || $0 ~ /FAILED:/)) {
    if ($0 ~ /FAILED:/) print
    else printf "[ninja %%s/%%s]\n", m[1], m[2]
    fflush()
  }
  next
}
/^-- Performing Test / { next }
/^-- Check for working / { next }
/^-- Looking for / { next }
/^-- Detecting / { next }
/FAILED:|ninja: build stopped|subcommand failed|^RPM build errors:|^ERROR:|Cannot stat|cpio: |CMake Error|Killed|No space left|Cannot allocate memory/ {
  dumpbuf()
  print
  fflush()
  if ($0 ~ /FAILED:/) keep = 80
  next
}
keep > 0 { print; fflush(); keep--; next }
/^\+ \/usr\/bin\/cmake --build/ || /^Run Build Command/ || /^-- .+ project is/ || /^-- Build files have been written/ {
  print
  fflush()
  next
}
{
  buf[nbuf] = $0
  nbuf++
  if (nbuf > 80) {
    for (i = 1; i < nbuf; i++) buf[i - 1] = buf[i]
    nbuf--
  }
  next
}
OREON_AWK

oreon_ninja_filter() {
  gawk -f "$OREON_NINJA_FILTER"
}

oreon_build_fail_summary() {
  echo "========== OREON BUILD FAILED exit $1 =========="
  df -h "$RPM_BUILD_DIR" /builddir 2>/dev/null || df -h || true
  echo "check filtered output above for FAILED/error lines"
}

oreon_done() {
  if [ "$1" -ne 0 ]; then
    oreon_build_fail_summary "$1"
    exit "$1"
  fi
}

# Remember old values to reset to
OLD_PATH="$PATH"
OLD_LD_LIBRARY_PATH="$LD_LIBRARY_PATH"
OLD_CWD="$PWD"

%global builddir_instrumented $RPM_BUILD_DIR/instrumented-llvm

#region LLVM lit
%if %{with python_lit}
pushd utils/lit
%pyproject_wheel
popd
%endif
#endregion LLVM lit


#region cmake options

# Common cmake arguments used by both the normal build and bundle_compat_lib.
# Any ABI-affecting flags should be in here.
%global cmake_common_args \\\
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \\\
    -DLLVM_ENABLE_RTTI=ON \\\
    -DLLVM_USE_PERF=ON \\\
    -DLLVM_TARGETS_TO_BUILD=%{targets_to_build} \\\
    -DBUILD_SHARED_LIBS=OFF \\\
    -DLLVM_BUILD_LLVM_DYLIB=ON \\\
    -DLLVM_LINK_LLVM_DYLIB=ON \\\
    -DLLVM_DYLIB_COMPONENTS=all \\\
    -DCLANG_LINK_CLANG_DYLIB=ON \\\
    -DLLVM_ENABLE_FFI:BOOL=ON \\\
    -DLLVM_ENABLE_EH=OFF

%if %reduce_debuginfo == 1
	%global cmake_common_args %{cmake_common_args} -DCMAKE_C_FLAGS_RELWITHDEBINFO="%{optflags} -DNDEBUG"
	%global cmake_common_args %{cmake_common_args} -DCMAKE_CXX_FLAGS_RELWITHDEBINFO="%{optflags} -DNDEBUG"
%endif

%global cmake_config_args %{cmake_common_args}

#region clang options
%global cmake_config_args %{cmake_config_args} \\\
	-DCLANG_BUILD_EXAMPLES:BOOL=OFF \\\
	-DCLANG_CONFIG_FILE_SYSTEM_DIR=%{_sysconfdir}/%{pkg_name_clang}/ \\\
	-DCLANG_DEFAULT_PIE_ON_LINUX=ON \\\
	-DCLANG_DEFAULT_UNWINDLIB=libgcc \\\
	-DCLANG_ENABLE_ARCMT:BOOL=ON \\\
	-DCLANG_ENABLE_STATIC_ANALYZER:BOOL=ON \\\
	-DCLANG_INCLUDE_DOCS:BOOL=%{build_docs_toggle} \\\
	-DCLANG_INCLUDE_TESTS:BOOL=ON \\\
	-DCLANG_PLUGIN_SUPPORT:BOOL=ON \\\
	-DCLANG_REPOSITORY_STRING="%{?dist_vendor} %{version}-%{release}" \\\
	-DLLVM_EXTERNAL_CLANG_TOOLS_EXTRA_SOURCE_DIR=../clang-tools-extra

%if %{with compat_build}
%global cmake_config_args %{cmake_config_args} \\\
	-DCLANG_RESOURCE_DIR=../../../lib/clang/%{maj_ver}
%else
%global cmake_config_args %{cmake_config_args} \\\
	-DCLANG_RESOURCE_DIR=../lib/clang/%{maj_ver}
%endif
#endregion clang options

#region compiler-rt options
%global cmake_config_args %{cmake_config_args} \\\
	-DCOMPILER_RT_INCLUDE_TESTS:BOOL=OFF \\\
	-DCOMPILER_RT_INSTALL_PATH=%{_prefix}/lib/clang/%{maj_ver} \\\
	-DLLVM_BUILD_EXTERNAL_COMPILER_RT:BOOL=ON
#endregion compiler-rt options

#region docs options

# Add all *enabled* documentation targets (no doxygen but sphinx)
%global cmake_config_args %{cmake_config_args} \\\
	-DLLVM_ENABLE_DOXYGEN:BOOL=OFF \\\
	-DLLVM_ENABLE_SPHINX:BOOL=%{build_docs_toggle} \\\
	-DLLVM_BUILD_DOCS:BOOL=%{build_docs_toggle}

# Configure sphinx:
# Build man-pages but no HTML docs using sphinx
%global cmake_config_args %{cmake_config_args} \\\
	-DSPHINX_EXECUTABLE=/usr/bin/sphinx-build-3 \\\
	-DSPHINX_OUTPUT_HTML:BOOL=OFF \\\
	-DSPHINX_OUTPUT_MAN:BOOL=%{build_docs_toggle} \\\
	-DSPHINX_WARNINGS_AS_ERRORS=OFF
#endregion docs options

#region lldb options
%if %{with lldb}
%if %{with compat_build}
	%global cmake_config_args %{cmake_config_args} -DLLDB_ENABLE_PYTHON=OFF
%endif
%ifarch ppc64le
	%global cmake_config_args %{cmake_config_args} -DLLDB_TEST_USER_ARGS=--skip-category=watchpoint
%endif
%global cmake_config_args %{cmake_config_args} -DLLDB_INCLUDE_TESTS:BOOL=OFF
%endif
#endregion lldb options

#region libcxx options
%if %{with libcxx}
%global cmake_config_args %{cmake_config_args}  \\\
	-DCMAKE_POSITION_INDEPENDENT_CODE=ON \\\
	-DLIBCXX_INCLUDE_BENCHMARKS=OFF \\\
	-DLIBCXX_STATICALLY_LINK_ABI_IN_STATIC_LIBRARY=ON \\\
	-DLIBCXX_ENABLE_ABI_LINKER_SCRIPT=ON \\\
	-DLIBCXXABI_USE_LLVM_UNWINDER=OFF \\\
	-DLIBUNWIND_INSTALL_INCLUDE_DIR=%{_includedir}/llvm-libunwind

# If we don't set the .._INSTALL_LIBRARY_DIR variables,
# the *.so files will be placed in a subdirectory that includes the triple
%global cmake_config_args %{cmake_config_args}  \\\
	-DLIBCXX_INSTALL_LIBRARY_DIR=%{_libdir} \\\
	-DLIBCXXABI_INSTALL_LIBRARY_DIR=%{_libdir} \\\
	-DLIBUNWIND_INSTALL_LIBRARY_DIR=%{_libdir}

# If we don't adjust this, we will install into this unwanted location:
# /usr/include/i686-redhat-linux-gnu/c++/v1/__config_site
%global cmake_config_args %{cmake_config_args}  \\\
  -DLIBCXX_INSTALL_INCLUDE_TARGET_DIR=%{_includedir}/c++/v1 \\\
  -DLIBCXX_INSTALL_INCLUDE_DIR=%{_includedir}/c++/v1 \\\
  -DLIBCXX_INSTALL_MODULES_DIR=%{_datadir}/libc++/v1 \\\
  -DLIBCXXABI_INSTALL_INCLUDE_DIR=%{_includedir}/c++/v1

%endif
#endregion libcxx options

#region llvm options
%global cmake_config_args %{cmake_config_args}  \\\
	-DLLVM_APPEND_VC_REV:BOOL=OFF \\\
	-DLLVM_BUILD_EXAMPLES:BOOL=OFF \\\
	-DLLVM_BUILD_RUNTIME:BOOL=ON \\\
	-DLLVM_BUILD_TOOLS:BOOL=ON \\\
	-DLLVM_BUILD_UTILS:BOOL=ON \\\
	-DLLVM_DEFAULT_TARGET_TRIPLE=%{llvm_triple} \\\
	-DLLVM_ENABLE_LIBCXX:BOOL=OFF \\\
	-DLLVM_ENABLE_PER_TARGET_RUNTIME_DIR=ON \\\
	-DLLVM_ENABLE_PROJECTS="%{projects}" \\\
	-DLLVM_ENABLE_RUNTIMES="%{runtimes}" \\\
	-DLLVM_ENABLE_ZLIB:BOOL=FORCE_ON \\\
	-DLLVM_ENABLE_ZSTD:BOOL=FORCE_ON \\\
	-DLLVM_EXPERIMENTAL_TARGETS_TO_BUILD=%{experimental_targets_to_build} \\\
	-DLLVM_INCLUDE_BENCHMARKS=OFF \\\
	-DLLVM_INCLUDE_EXAMPLES:BOOL=OFF \\\
	-DLLVM_INCLUDE_TOOLS:BOOL=ON \\\
	-DLLVM_INCLUDE_UTILS:BOOL=ON \\\
	-DLLVM_INSTALL_TOOLCHAIN_ONLY:BOOL=OFF \\\
	-DLLVM_INSTALL_UTILS:BOOL=ON \\\
	-DLLVM_PARALLEL_LINK_JOBS=1 \\\
	-DLLVM_TOOLS_INSTALL_DIR:PATH=bin \\\
	-DLLVM_UNREACHABLE_OPTIMIZE:BOOL=OFF \\\
	-DLLVM_UTILS_INSTALL_DIR:PATH=bin
#endregion llvm options

#region mlir options
%if %{with mlir}
%global cmake_config_args %{cmake_config_args} \\\
        -DMLIR_INCLUDE_DOCS:BOOL=%{build_docs_toggle} \\\
        -DMLIR_INCLUDE_TESTS:BOOL=ON \\\
        -DMLIR_INCLUDE_INTEGRATION_TESTS:BOOL=OFF \\\
        -DMLIR_INSTALL_AGGREGATE_OBJECTS=OFF \\\
        -DMLIR_LINK_MLIR_DYLIB=ON \\\
        -DMLIR_BUILD_MLIR_C_DYLIB=ON \\\
        -DMLIR_ENABLE_BINDINGS_PYTHON:BOOL=%{mlir_python_toggle} \\\
        -DMLIR_ENABLE_EXECUTION_ENGINE:BOOL=%{mlir_jit}
%endif
#endregion mlir options

#region openmp options
%global cmake_config_args %{cmake_config_args} \\\
	-DOPENMP_INSTALL_LIBDIR=%{unprefixed_libdir} \\\
	-DLIBOMP_INSTALL_ALIASES=OFF

%if %{with offload}
# We reset the cxxflags to "" here because this is compiling for a GPU
# target, where our cflags are either questionable or actively wrong.
%global cmake_config_args %{cmake_config_args} \\\
  -DRUNTIMES_amdgcn-amd-amdhsa_CMAKE_CXX_FLAGS="" \\\
  -DRUNTIMES_nvptx64-nvidia-cuda_CMAKE_CXX_FLAGS="" \\\
  -DRUNTIMES_amdgcn-amd-amdhsa_CMAKE_EXE_LINKER_FLAGS="" \\\
  -DRUNTIMES_nvptx64-nvidia-cuda_CMAKE_EXE_LINKER_FLAGS="" \\\
  -DRUNTIMES_amdgcn-amd-amdhsa_CMAKE_SHARED_LINKER_FLAGS="" \\\
  -DRUNTIMES_nvptx64-nvidia-cuda_CMAKE_SHARED_LINKER_FLAGS="" \\\
  -DRUNTIMES_amdgcn-amd-amdhsa_CMAKE_MODULE_LINKER_FLAGS="" \\\
  -DRUNTIMES_nvptx64-nvidia-cuda_CMAKE_MODULE_LINKER_FLAGS="" \\\
  -DRUNTIMES_amdgcn-amd-amdhsa_CMAKE_STATIC_LINKER_FLAGS="" \\\
  -DRUNTIMES_nvptx64-nvidia-cuda_CMAKE_STATIC_LINKER_FLAGS="" \\\
  -DRUNTIMES_amdgcn-amd-amdhsa_LLVM_ENABLE_RUNTIMES="openmp"
%endif
#endregion openmp options

#region polly options
%if %{with polly}
%global cmake_config_args %{cmake_config_args} \\\
  -DLLVM_POLLY_LINK_INTO_TOOLS=OFF
%endif
#endregion polly options

#region flang options
%if %{with flang}
%global cmake_config_args %{cmake_config_args} \\\
  -DFLANG_INCLUDE_DOCS:BOOL=%{build_docs_toggle}
# Build both, shared and static flang runtime objects.
# See also https://llvm.org/devmtg/2025-04/slides/quick_talk/kruse_flang-rt.pdf
%global cmake_config_args %{cmake_config_args} \\\
  -DFLANG_RT_ENABLE_SHARED:BOOL=ON \\\
  -DFLANG_RT_ENABLE_STATIC:BOOL=ON \\\
  -DFLANG_RT_INSTALL_RESOURCE_LIB_PATH=%{_libdir}
# The amount of RAM used per process has been set by trial and error.
# This number may increase/decrease from time to time and may require changes.
# We prefer to be on the safe side in order to avoid spurious errors.
%global cmake_config_args %{cmake_config_args} \\\
  -DFLANG_PARALLEL_COMPILE_JOBS=%{lua: print_max_procs(3072)}
%endif
#endregion flang options

#region libclc options
%if %{with libclc}

# Build SPIR-V targets with the SPIR-V backend, reset CXX flags and build libclc
# runtime
%global cmake_config_args %{cmake_config_args} \\\
  -DRUNTIMES_spirv32-unknown-unknown_LIBCLC_USE_SPIRV_BACKEND:BOOL=ON \\\
  -DRUNTIMES_spirv64-unknown-unknown_LIBCLC_USE_SPIRV_BACKEND:BOOL=ON \\\
  -DRUNTIMES_spirv32-unknown-unknown_CMAKE_CXX_FLAGS="" \\\
  -DRUNTIMES_spirv64-unknown-unknown_CMAKE_CXX_FLAGS="" \\\
  -DRUNTIMES_amdgcn-amd-amdhsa-llvm_CMAKE_CXX_FLAGS="" \\\
  -DRUNTIMES_spirv32-unknown-unknown_LLVM_ENABLE_RUNTIMES="libclc" \\\
  -DRUNTIMES_spirv64-unknown-unknown_LLVM_ENABLE_RUNTIMES="libclc" \\\
  -DRUNTIMES_amdgcn-amd-amdhsa-llvm_LLVM_ENABLE_RUNTIMES="libclc"
%endif
#endregion libclc options

%if %{with offload} ||  %{with libclc}
# For the NVIDIA triple we potentially build both, openmp and libclc
%global combined_runtimes %{?with_offload:openmp%{?with_libclc:;}}%{?with_libclc:libclc}
%global cmake_config_args %{cmake_config_args} \\\
  -DRUNTIMES_nvptx64-nvidia-cuda_LLVM_ENABLE_RUNTIMES="%{combined_runtimes}"

%global cmake_config_args %{cmake_config_args} \\\
  -DLLVM_RUNTIME_TARGETS="%{runtime_targets}"
%endif

#region test options
%global cmake_config_args %{cmake_config_args} \\\
	-DLLVM_BUILD_TESTS:BOOL=%{?with_check:ON}%{!?with_check:OFF} \\\
	-DLLVM_INCLUDE_TESTS:BOOL=ON \\\
	-DLLVM_INSTALL_GTEST:BOOL=ON \\\
	-DLLVM_LIT_ARGS="-vv"

%if %{with lto_build}
	%global cmake_config_args %{cmake_config_args} -DLLVM_UNITTEST_LINK_FLAGS="-fno-lto"
%endif
#endregion test options

#region misc options
%global cmake_config_args %{cmake_config_args} \\\
	-DCMAKE_INSTALL_PREFIX=%{install_prefix} \\\
	-DENABLE_LINKER_BUILD_ID:BOOL=ON \\\
	-DPython3_EXECUTABLE=%{__python3}

%if %{with offload}
%global cmake_config_args %{cmake_config_args} \\\
	-DOFFLOAD_INSTALL_LIBDIR=%{unprefixed_libdir}
%endif

# During the build, we use both the system clang and the just-built clang, and
# they need to use the system and just-built shared objects respectively. If
# we use LD_LIBRARY_PATH to point to our build directory, the system clang
# may use the just-built shared objects instead, which may not be compatible
# even if the version matches (e.g. when building compat libs or different rcs).
# Instead, we make use of rpath during the build and only strip it on
# installation using the CMAKE_SKIP_INSTALL_RPATH option.
%global cmake_config_args %{cmake_config_args} -DCMAKE_SKIP_INSTALL_RPATH:BOOL=ON
%global cmake_config_args %{cmake_config_args} -DLLVM_BINUTILS_INCDIR=%{_includedir}

	%global cmake_config_args %{cmake_config_args} -DPPC_LINUX_DEFAULT_IEEELONGDOUBLE=ON

%if 0%{?__isa_bits} == 64
	%global cmake_config_args %{cmake_config_args} -DLLVM_LIBDIR_SUFFIX=64
%endif

%if %{with snapshot_build}
	%global cmake_config_args %{cmake_config_args} -DLLVM_VERSION_SUFFIX="%{llvm_snapshot_version_suffix}"
%else
%if %{without compat_build}
	%global cmake_config_args %{cmake_config_args} -DLLVM_VERSION_SUFFIX=''
%endif
%endif

%ifarch x86_64
	%global cmake_config_args %{cmake_config_args} -DCMAKE_SHARED_LINKER_FLAGS="$LDFLAGS -Wl,-z,cet-report=error"
%endif

# This option uses the NUMBER_OF_LOGICAL_CORES query in CMake which doesn't
# https://gitlab.kitware.com/cmake/cmake/-/issues/26619
# We noticed errors on riscv64 where the amount of RAM/job available was
# 1024MiB. Increase the RAM/compile job in order to avoid OOMs.
%global cmake_config_args %{cmake_config_args} -DLLVM_RAM_PER_COMPILE_JOB=1536
#endregion misc options

extra_cmake_args=''
# TSan does not support 5-level page tables (https://github.com/llvm/llvm-project/issues/111492)
# so do not run tests using tsan on systems that potentially use 5-level page tables.
if grep 'flags.*la57' /proc/cpuinfo; then
  extra_cmake_args="$extra_cmake_args -DOPENMP_TEST_ENABLE_TSAN=OFF"
fi
#endregion cmake options

%if %{with pgo}
#region Instrument LLVM
%global __cmake_builddir %{builddir_instrumented}

# For -Wno-backend-plugin see https://llvm.org/docs/HowToBuildWithPGO.html
#%%global optflags_for_instrumented %(echo %{optflags} -Wno-backend-plugin)

%global cmake_config_args_instrumented %{cmake_config_args} \\\
  -DLLVM_ENABLE_PROJECTS:STRING="clang;lld" \\\
  -DLLVM_ENABLE_RUNTIMES="compiler-rt" \\\
  -DLLVM_TARGETS_TO_BUILD=Native \\\
  -DCMAKE_BUILD_TYPE:STRING=Release \\\
  -DCMAKE_INSTALL_PREFIX=%{builddir_instrumented} \\\
  -DCLANG_INCLUDE_DOCS:BOOL=OFF  \\\
  -DLLVM_BUILD_DOCS:BOOL=OFF  \\\
  -DLLVM_BUILD_UTILS:BOOL=OFF  \\\
  -DLLVM_ENABLE_DOXYGEN:BOOL=OFF  \\\
  -DLLVM_ENABLE_SPHINX:BOOL=OFF  \\\
  -DLLVM_INCLUDE_DOCS:BOOL=OFF  \\\
  -DLLVM_INCLUDE_TESTS:BOOL=OFF  \\\
  -DLLVM_INSTALL_UTILS:BOOL=OFF  \\\
  -DCLANG_BUILD_EXAMPLES:BOOL=OFF \\\
   \\\
  -DLLVM_BUILD_INSTRUMENTED=IR \\\
  -DLLVM_BUILD_RUNTIME=No \\\
  -DLLVM_ENABLE_LTO:BOOL=Thin \\\
  -DLLVM_USE_LINKER=lld

# CLANG_INCLUDE_TESTS=ON is needed to make the target "generate-profdata" available
%global cmake_config_args_instrumented %{cmake_config_args_instrumented} \\\
  -DCLANG_INCLUDE_TESTS:BOOL=ON

# LLVM_INCLUDE_UTILS=ON is needed because the tests enabled by CLANG_INCLUDE_TESTS=ON
# require "FileCheck", "not", "count", etc.
%global cmake_config_args_instrumented %{cmake_config_args_instrumented} \\\
  -DLLVM_INCLUDE_UTILS:BOOL=ON

# LLVM Profile Warning: Unable to track new values: Running out of static counters.
# Consider using option -mllvm -vp-counters-per-site=<n> to allocate more value profile
# counters at compile time.
%global cmake_config_args_instrumented %{cmake_config_args_instrumented} \\\
  -DLLVM_VP_COUNTERS_PER_SITE=8

%if %{defined host_clang_maj_ver}
%global profdata %{_bindir}/llvm-profdata-%{host_clang_maj_ver}
%global cxxfilt %{_bindir}/llvm-cxxfilt-%{host_clang_maj_ver}
%else
%global profdata %{_bindir}/llvm-profdata
%global cxxfilt %{_bindir}/llvm-cxxfilt
%endif
%global cmake_config_args_instrumented %{cmake_config_args_instrumented} \\\
  -DLLVM_PROFDATA=%{profdata}

# TODO(kkleine): Should we see warnings like:
# "function control flow change detected (hash mismatch)"
# then read https://issues.chromium.org/issues/40633598 again.
%cmake -G Ninja %{cmake_config_args_instrumented} $extra_cmake_args

(
%cmake_build --target libclang-cpp.so
) 2>&1 | oreon_ninja_filter
oreon_done ${PIPESTATUS[0]}

(
%cmake_build --target clang
) 2>&1 | oreon_ninja_filter
oreon_done ${PIPESTATUS[0]}

(
%cmake_build --target lld
) 2>&1 | oreon_ninja_filter
oreon_done ${PIPESTATUS[0]}

(
%cmake_build --target llvm-ar
) 2>&1 | oreon_ninja_filter
oreon_done ${PIPESTATUS[0]}

(
%cmake_build --target llvm-ranlib
) 2>&1 | oreon_ninja_filter
oreon_done ${PIPESTATUS[0]}
#endregion Instrument LLVM

#region Perf training
(
%cmake_build --target generate-profdata
) 2>&1 | oreon_ninja_filter
oreon_done ${PIPESTATUS[0]}

# Show top 10 functions in the profile
%{profdata} show --topn=10 %{builddir_instrumented}/tools/clang/utils/perf-training/clang.profdata | %{cxxfilt}

cp %{builddir_instrumented}/tools/clang/utils/perf-training/clang.profdata $RPM_BUILD_DIR/result.profdata

# The instrumented files are not needed anymore.
# Remove them in order to free disk space (~10GiB).
rm -rf %{builddir_instrumented}

#endregion Perf training
%endif

#region Final stage

#region reset paths and globals
function reset_paths {
	export PATH="$OLD_PATH"
	export LD_LIBRARY_PATH="$OLD_LD_LIBRARY_PATH"
}
reset_paths

cd $OLD_CWD
%global _vpath_srcdir .
%global __cmake_builddir %{_vpath_builddir}
#endregion reset paths and globals

%global extra_cmake_opts %{nil}

%if %{with pgo}
  %global extra_cmake_opts %{extra_cmake_opts} -DLLVM_PROFDATA_FILE=$RPM_BUILD_DIR/result.profdata
  # There were a couple of errors that I ran into. One basically said:
  #
  #  Error: LLVM Profile Warning: Unable to track new values: Running out of
  #  static counters. Consider using option -mllvm -vp-counters-per-site=<n> to
  #  allocate more value profile counters at compile time.
  #
  # As a solution I’ve added the --vp-counters-per-site option but this resulted
  # in a follow-up error:
  #
  #   Error: clang (LLVM option parsing): for the --vp-counters-per-site option:
  #   may only occur zero or one times!
  #
  # The solution was to modify vp-counters-per-site option through
  # LLVM_VP_COUNTERS_PER_SITE instead of adding it, hence the
  # -DLLVM_VP_COUNTERS_PER_SITE=8.
  %global extra_cmake_opts %{extra_cmake_opts} -DLLVM_VP_COUNTERS_PER_SITE=8
%endif

%if 0%{with lto_build}
  %global extra_cmake_opts %{extra_cmake_opts} -DLLVM_ENABLE_LTO:BOOL=Thin
%endif

%if 0%{with use_lld}
%global extra_cmake_opts %{extra_cmake_opts} -DLLVM_USE_LINKER=lld
%endif

%cmake -G Ninja %{cmake_config_args} %{extra_cmake_opts} $extra_cmake_args

# Build libLLVM.so first.  This ensures that when libLLVM.so is linking, there
# are no other compile jobs running.  This will help reduce OOM errors on the
# builders without having to artificially limit the number of concurrent jobs.
(
%cmake_build --target LLVM
) 2>&1 | oreon_ninja_filter
oreon_done ${PIPESTATUS[0]}

# Also build libclang-cpp.so separately to avoid OOM errors.
# This is to fix occasional OOM errors on the ppc64le COPR builders.
(
%cmake_build --target libclang-cpp.so
) 2>&1 | oreon_ninja_filter
oreon_done ${PIPESTATUS[0]}

# Same for the three large MLIR dylibs.
%if %{with mlir}
(
%cmake_build --target libMLIR.so
) 2>&1 | oreon_ninja_filter
oreon_done ${PIPESTATUS[0]}

(
%cmake_build --target libMLIR-C.so
) 2>&1 | oreon_ninja_filter
oreon_done ${PIPESTATUS[0]}

%if %{with mlir_python}
(
%cmake_build --target libMLIRPythonCAPI.so
) 2>&1 | oreon_ninja_filter
oreon_done ${PIPESTATUS[0]}
%endif
%endif

(
%cmake_build
) 2>&1 | oreon_ninja_filter
oreon_done ${PIPESTATUS[0]}

# If we don't build the runtimes target here, we'll have to wait for the %%check
# section until these files are available but they need to be installed.
#
#   /usr/lib64/libomptarget.devicertl.a
#   /usr/lib64/libomptarget-amdgpu-*.bc
#   /usr/lib64/libomptarget-nvptx-*.bc
(
%cmake_build --target runtimes
) 2>&1 | oreon_ninja_filter
oreon_done ${PIPESTATUS[0]}
#endregion Final stage

%if %{with lto_build}
# The LTO cache is not needed anymore.
# Remove it in order to free disk space.
rm -rfv %{_vpath_builddir}/lto.cache
%endif

# Strip debug info from static libraries before the install phase because
# LLVM already consumes a lot of disk space (i.e. > 150GiB).
# The install phase duplicates files on disk, causing errors if the disk is
# too small.
RPM_BUILD_ROOT=$(realpath ..)/%{build_libdir} %__brp_strip_static_archive

#region compat lib
cd ..

%if %{with bundle_compat_lib}

# MIPS and Arm targets were disabled in LLVM 20, but we still need them
# enabled for the compat libraries.
%cmake -S ../llvm-project-%{compat_ver}.src/llvm -B ../llvm-compat-libs -G Ninja \
    -DCMAKE_INSTALL_PREFIX=%{buildroot}%{_libdir}/llvm%{compat_maj_ver}/ \
    -DCMAKE_SKIP_RPATH=ON \
    -DLLVM_ENABLE_PROJECTS="clang;lldb" \
    -DLLVM_INCLUDE_BENCHMARKS=OFF \
    -DLLVM_INCLUDE_TESTS=OFF \
    %{cmake_common_args}



%ninja_build -C ../llvm-compat-libs LLVM
%ninja_build -C ../llvm-compat-libs libclang.so
%ninja_build -C ../llvm-compat-libs libclang-cpp.so
%ninja_build -C ../llvm-compat-libs liblldb.so

%endif
#endregion compat lib
#endregion build

#region install
%install
#region LLVM installation

pushd llvm

%if %{with python_lit}
pushd utils/lit
%pyproject_install

# Strip out #!/usr/bin/env python
sed -i -e '1{\@^#!/usr/bin/env python@d}' %{buildroot}%{python3_sitelib}/lit/*.py
popd
%endif

%cmake_install

popd

mkdir -p %{buildroot}/%{_bindir}

# Install binaries needed for lit tests
%global test_binaries llvm-isel-fuzzer llvm-opt-fuzzer

for f in %{test_binaries}
do
    install -m 0755 llvm/%{_vpath_builddir}/bin/$f %{buildroot}%{install_bindir}
    chrpath --delete %{buildroot}%{install_bindir}/$f
done

# Install libraries needed for unittests
install %{build_libdir}/libLLVMTestingSupport.a %{buildroot}%{install_libdir}
install %{build_libdir}/libLLVMTestingAnnotations.a %{buildroot}%{install_libdir}

# Fix multi-lib
%if %{with multilib}
%multilib_fix_c_header --file %{install_includedir}/llvm/Config/llvm-config.h
%endif

%if %{without compat_build}

# Add symlink to lto plugin in the binutils plugin directory.
%{__mkdir_p} %{buildroot}%{_libdir}/bfd-plugins/
ln -s -t %{buildroot}%{_libdir}/bfd-plugins/ ../LLVMgold.so

%else

# Create ld.so.conf.d entry
mkdir -p %{buildroot}%{_sysconfdir}/ld.so.conf.d
cat >> %{buildroot}%{_sysconfdir}/ld.so.conf.d/%{pkg_name_llvm}-%{_arch}.conf << EOF
%{install_libdir}
EOF

%endif

mkdir -p %{buildroot}%{install_datadir}/llvm-cmake
cp -Rv cmake/* %{buildroot}%{install_datadir}/llvm-cmake

# Install a placeholder to redirect users of the formerly shipped
# HTML documentation to the upstream HTML documentation.
mkdir -pv %{buildroot}%{_pkgdocdir}/html
cat <<EOF > %{buildroot}%{_pkgdocdir}/html/index.html
<!doctype html>
<html lang=en>
  <head>
    <title>LLVM %{maj_ver}.%{min_ver} documentation</title>
  </head>
  <body>
  <h1>
    LLVM %{maj_ver}.%{min_ver} Documentation
  </h1>
  <ul>
    <li>
      <a href="https://releases.llvm.org/%{maj_ver}.%{min_ver}.0/docs/index.html">
        Click here for the upstream documentation of LLVM %{maj_ver}.%{min_ver}.
      </a>
    </li>
    <li>
      <a href="https://llvm.org/docs/">
        Click here for the latest upstream documentation of LLVM.
      </a>
    </li>
  </ul>
  </body>
</html>
EOF

#endregion LLVM installation

#region CLANG installation

# Add a symlink in bindir to clang-format-diff
ln -s ../share/clang/clang-format-diff.py %{buildroot}%{install_bindir}/clang-format-diff

# Install the PGO profile that was used to build this LLVM into the clang package
%if 0%{with pgo}
cp -v $RPM_BUILD_DIR/result.profdata %{buildroot}%{install_datadir}/llvm-pgo.profdata
%endif

# File in the macros file for other packages to use.  We are not doing this
# in the compat package, because the version macros would # conflict with
# eachother if both clang and the clang compat package were installed together.
%if %{without compat_build}
install -p -m0644 -D %{SOURCE2005} %{buildroot}%{_rpmmacrodir}/macros.%{pkg_name_clang}
sed -i -e "s|@@CLANG_MAJOR_VERSION@@|%{maj_ver}|" \
       -e "s|@@CLANG_MINOR_VERSION@@|%{min_ver}|" \
       -e "s|@@CLANG_PATCH_VERSION@@|%{patch_ver}|" \
       %{buildroot}%{_rpmmacrodir}/macros.%{pkg_name_clang}

# install scanbuild-py to python sitelib.
mv %{buildroot}%{install_prefix}/lib/{libear,libscanbuild} %{buildroot}%{python3_sitelib}
# Cannot use {libear,libscanbuild} style expansion in py_byte_compile.
%py_byte_compile %{__python3} %{buildroot}%{python3_sitelib}/libear
%py_byte_compile %{__python3} %{buildroot}%{python3_sitelib}/libscanbuild

# Move emacs integration files to the correct directory
mkdir -p %{buildroot}%{_emacs_sitestartdir}
for f in clang-format.el clang-include-fixer.el; do
mv %{buildroot}{%{install_datadir}/clang,%{_emacs_sitestartdir}}/$f
done

%else

# Not sure where to put these python modules for the compat build.
rm -Rf %{buildroot}%{install_prefix}/lib/{libear,libscanbuild}
rm %{buildroot}%{install_bindir}/scan-build-py

# Not sure where to put the emacs integration files for the compat build.
rm -Rf %{buildroot}%{install_datadir}/clang/*.el

%endif

# install clang python bindings
mkdir -p %{buildroot}%{install_pythondir}/clang/
# If we don't default to true here, we'll see this error:
# install: omitting directory 'bindings/python/clang/__pycache__'
# NOTE: this only happens if we include the gdb plugin of libomp.
# Remove the plugin with command and we're good: rm -rf %{buildroot}/%{_datarootdir}/gdb
install -p -m644 clang/bindings/python/clang/* %{buildroot}%{install_pythondir}/clang/
%py_byte_compile %{__python3} %{buildroot}%{install_pythondir}/clang/

# Create manpage symlink for clang++
ln -s clang-%{maj_ver}.1 %{buildroot}%{install_mandir}/man1/clang++.1

# Fix permissions of scan-view scripts
chmod a+x %{buildroot}%{install_datadir}/scan-view/{Reporter.py,startfile.py}

# multilib fix
%if %{with multilib}
%multilib_fix_c_header --file %{install_includedir}/clang/Config/config.h
%endif

# remove editor integrations (bbedit, sublime, emacs, vim)
rm -vf %{buildroot}%{install_datadir}/clang/clang-format-bbedit.applescript
rm -vf %{buildroot}%{install_datadir}/clang/clang-format-sublime.py*

rm -vf %{buildroot}%{install_datadir}/clang/bash-autocomplete.sh

%if %{without compat_build}
# Move clang resource directory to default prefix.
mkdir -p %{buildroot}%{_prefix}/lib/clang
mv %{buildroot}%{install_prefix}/lib/clang/%{maj_ver} %{buildroot}%{_prefix}/lib/clang/%{maj_ver}
%endif
# Create any missing sub-directories in the clang resource directory.
mkdir -p %{buildroot}%{_prefix}/lib/clang/%{maj_ver}/{bin,include,lib,share}/

# Add versioned resource directory macro
mkdir -p %{buildroot}%{_rpmmacrodir}/
echo "%%clang%{maj_ver}_resource_dir %%{_prefix}/lib/clang/%{maj_ver}" >> %{buildroot}%{_rpmmacrodir}/macros.%{pkg_name_clang}

mkdir -p %{buildroot}%{_sysconfdir}/%{pkg_name_clang}/
echo " %{cfg_file_content}" >> %{buildroot}%{_sysconfdir}/%{pkg_name_clang}/%{_target_platform}-clang.cfg
echo " %{cfg_file_content}" >> %{buildroot}%{_sysconfdir}/%{pkg_name_clang}/%{_target_platform}-clang++.cfg
%ifarch x86_64
# On x86_64, install an additional set of config files so -m32 works.
echo " %{cfg_file_content}" >> %{buildroot}%{_sysconfdir}/%{pkg_name_clang}/i386-redhat-linux-gnu-clang.cfg
echo " %{cfg_file_content}" >> %{buildroot}%{_sysconfdir}/%{pkg_name_clang}/i386-redhat-linux-gnu-clang++.cfg
%endif


#endregion CLANG installation

#region COMPILER-RT installation

# Triple where compiler-rt libs are installed. If it differs from llvm_triple, then there is
# also a symlink llvm_triple -> compiler_rt_triple.
%global compiler_rt_triple %{llvm_triple}

%ifarch ppc64le
# Fix install path on ppc64le so that the directory name matches the triple used
# by clang.
mkdir -pv %{buildroot}%{_prefix}/lib/clang/%{maj_ver}/lib/%{llvm_triple}
mv %{buildroot}%{_prefix}/lib/clang/%{maj_ver}/lib/powerpc64le-redhat-linux-gnu/* %{buildroot}%{_prefix}/lib/clang/%{maj_ver}/lib/%{llvm_triple}
%endif

%ifarch %{ix86}
# Fix install path on ix86 so that the directory name matches the triple used
# by clang on both actual ix86 (i686) and on x86_64 with -m32 (i386):
%global compiler_rt_triple i386-redhat-linux-gnu
%if "%{llvm_triple}" != "%{compiler_rt_triple}"
ln -s %{compiler_rt_triple} %{buildroot}%{_prefix}/lib/clang/%{maj_ver}/lib/%{llvm_triple}
%endif
%endif

#endregion COMPILER-RT installation

#region OPENMP installation

# Remove static libraries with equivalent shared libraries
rm -rf %{buildroot}%{install_libdir}/libarcher_static.a

# Remove the openmp gdb plugin for now
rm -rf %{buildroot}/%{install_datadir}/gdb
# # TODO(kkleine): These was added to avoid a permission issue
# chmod go+w %{buildroot}/%{_datarootdir}/gdb/python/ompd/ompdModule.so
# chmod +w %{buildroot}/%{_datarootdir}/gdb/python/ompd/ompdModule.so

%if %{with offload}
rm -f %{buildroot}%{install_bindir}/llvm-offload-device-info
rm -f %{buildroot}%{install_bindir}/llvm-omp-kernel-replay
%endif

#endregion OPENMP installation

#region LLD installation

%if %{without compat_build}
# Required when using update-alternatives:
touch %{buildroot}%{_bindir}/ld
%endif

%if %{build_docs}
install -D -m 644 -t  %{buildroot}%{install_mandir}/man1/ lld/docs/ld.lld.1
%endif

#endregion LLD installation

#region LLDB installation
%if %{with lldb}
%if %{with multilib}
%multilib_fix_c_header --file %{install_includedir}/lldb/Host/Config.h
%endif

%if %{without compat_build}
# Move python package out of llvm prefix.
mkdir -p %{buildroot}%{python3_sitearch}
mv %{buildroot}%{install_prefix}/%{_lib}/python%{python3_version}/site-packages/lldb %{buildroot}/%{python3_sitearch}
rmdir %{buildroot}%{install_prefix}/%{_lib}/python%{python3_version}/site-packages
rmdir %{buildroot}%{install_prefix}/%{_lib}/python%{python3_version}

# python: fix binary libraries location
liblldb=$(basename $(readlink -e %{buildroot}%{install_libdir}/liblldb.so))
ln -vsf "../../../${liblldb}" %{buildroot}%{python3_sitearch}/lldb/_lldb.so
%py_byte_compile %{__python3} %{buildroot}%{python3_sitearch}/lldb
%endif
%endif
#endregion LLDB installation

#region mlir installation
%if %{with mlir_python}
mkdir -p %{buildroot}/%{python3_sitearch}
mv %{buildroot}%{install_prefix}/python_packages/mlir_core/mlir %{buildroot}/%{python3_sitearch}
# These directories should be empty now.
rmdir %{buildroot}%{install_prefix}/python_packages/mlir_core %{buildroot}%{install_prefix}/python_packages
# Unneeded files.
rm -rf %{buildroot}%{install_prefix}/src/python
%endif
#endregion mlir installation

#region flang installation
%if %{with flang}
# Remove unnecessary files.
rm -rfv %{buildroot}%{install_libdir}/cmake/flang

# Remove runtime development headers (see https://github.com/llvm/llvm-project/pull/165610)
rm -rfv %{buildroot}%{install_includedir}/flang-rt

rm -v %{buildroot}%{install_libdir}/libFIRAnalysis.a \
      %{buildroot}%{install_libdir}/libFIRBuilder.a \
      %{buildroot}%{install_libdir}/libFIRCodeGen.a \
      %{buildroot}%{install_libdir}/libFIRCodeGenDialect.a \
      %{buildroot}%{install_libdir}/libFIRDialect.a \
      %{buildroot}%{install_libdir}/libFIRDialectSupport.a \
      %{buildroot}%{install_libdir}/libFIROpenACCSupport.a \
      %{buildroot}%{install_libdir}/libFIROpenMPSupport.a \
      %{buildroot}%{install_libdir}/libFIRSupport.a \
      %{buildroot}%{install_libdir}/libFIRTestAnalysis.a \
      %{buildroot}%{install_libdir}/libFIRTestOpenACCInterfaces.a \
      %{buildroot}%{install_libdir}/libFIRTransforms.a \
      %{buildroot}%{install_libdir}/libflangFrontend.a \
      %{buildroot}%{install_libdir}/libflangFrontendTool.a \
      %{buildroot}%{install_libdir}/libflangPasses.a \
      %{buildroot}%{install_libdir}/libFlangOpenMPTransforms.a \
      %{buildroot}%{install_libdir}/libFortranEvaluate.a \
      %{buildroot}%{install_libdir}/libFortranLower.a \
      %{buildroot}%{install_libdir}/libFortranParser.a \
      %{buildroot}%{install_libdir}/libFortranSemantics.a \
      %{buildroot}%{install_libdir}/libFortranSupport.a \
      %{buildroot}%{install_libdir}/libHLFIRDialect.a \
      %{buildroot}%{install_libdir}/libHLFIRTransforms.a \
      %{buildroot}%{install_libdir}/libCUFAttrs.a \
      %{buildroot}%{install_libdir}/libCUFDialect.a \
      %{buildroot}%{install_libdir}/libFortranDecimal.a \
      %{buildroot}%{install_libdir}/libFortranUtils.a \
      %{buildroot}%{install_libdir}/libFIROpenACCAnalysis.a \
      %{buildroot}%{install_libdir}/libFIROpenACCTransforms.a \
      %{buildroot}%{install_libdir}/libMIFDialect.a


# Remove header files that are only needed for writing plugins.
# TODO: Maybe we should package these in the future.
rm -Rf %{buildroot}%{install_includedir}/flang

# this is a test binary
rm -v %{buildroot}%{install_bindir}/f18-parse-demo

# Probably this directory already existed before
mkdir -pv %{buildroot}%{_sysconfdir}/%{pkg_name_clang}/
echo " %{cfg_file_content_flang}" >> %{buildroot}%{_sysconfdir}/%{pkg_name_clang}/%{_target_platform}-flang.cfg
%ifarch x86_64
# On x86_64, install an additional config file.
echo " %{cfg_file_content_flang}" >> %{buildroot}%{_sysconfdir}/%{pkg_name_clang}/i386-redhat-linux-gnu-flang.cfg
%endif
%endif
#endregion flang installation

#region libcxx installation
%if %{with libcxx}
# We can't install the unversionned path on default location because that would conflict with
#
# The versionned path has a different soname (libunwind.so.1 compared to
# libunwind.so.8) so they can live together in %%{_libdir}
#
# ABI wise, even though llvm-libunwind's library is named libunwind, it doesn't
# have the exact same ABI as gcc's libunwind (it actually provides a subset).
rm %{buildroot}%{_libdir}/libunwind.so
mkdir -p %{buildroot}/%{_libdir}/llvm-unwind/

pushd %{buildroot}/%{_libdir}/llvm-unwind
ln -s ../libunwind.so.1.0 libunwind.so
popd
%endif
#endregion libcxx installation

#region BOLT installation
# We don't ship libLLVMBOLT*.a
rm -f %{buildroot}%{install_libdir}/libLLVMBOLT*.a
#endregion BOLT installation

# Move files from src to dest and replace the old files in src with relative
# symlinks.
move_and_replace_with_symlinks() {
    local src="$1"
    local dest="$2"
    mkdir -p "$dest"

    # Change to source directory to simplify relative paths
    (cd "$src" && \
        find * -type d -exec mkdir -p "$dest/{}" \; && \
        find * \( -type f -o -type l \) -exec mv "$src/{}" "$dest/{}" \; \
             -exec ln -s --relative "$dest/{}" "$src/{}" \;)
}

%if %{build_docs} == 0
# Install the man pages before the symlinks below are created
cp -v ../%{src_manpage_tarball_dir}/* %{buildroot}%{install_mandir}/man1/
%if %{without flang}
rm %{buildroot}%{install_mandir}/man1/flang.1
%endif
%if %{without polly}
rm %{buildroot}%{install_mandir}/man1/polly.1
%endif
%if %{without lldb}
rm %{buildroot}%{install_mandir}/man1/lldb.1
rm %{buildroot}%{install_mandir}/man1/lldb-server.1
%endif
%endif

%if %{without compat_build}
# Move files from the llvm prefix to the system prefix and replace them with
# symlinks. We do it this way around because symlinks between multilib packages
# would conflict otherwise.
move_and_replace_with_symlinks %{buildroot}%{install_bindir} %{buildroot}%{_bindir}
ln -sfn clang %{buildroot}%{_bindir}/cc
move_and_replace_with_symlinks %{buildroot}%{install_libdir} %{buildroot}%{_libdir}
move_and_replace_with_symlinks %{buildroot}%{install_libexecdir} %{buildroot}%{_libexecdir}
move_and_replace_with_symlinks %{buildroot}%{install_includedir} %{buildroot}%{_includedir}
move_and_replace_with_symlinks %{buildroot}%{install_datadir} %{buildroot}%{_datadir}
%endif

# Create versioned symlinks for binaries.
# Do this at the end so it includes any files added by preceding steps.
mkdir -p %{buildroot}%{_bindir}
for f in %{buildroot}%{install_bindir}/*; do
  filename=`basename $f`
  if [[ "$filename" =~ ^(lit|ld|clang-%{maj_ver}|flang-%{maj_ver})$ ]]; then
    continue
  fi
%if %{with compat_build}
    ln -s ../../%{install_bindir}/$filename %{buildroot}/%{_bindir}/$filename-%{maj_ver}
%else
    # clang-NN and flang-NN are already created by the build system.
    if [[ "$filename" =~ ^(clang|flang)$ ]]; then
      continue
    fi
    ln -s $filename %{buildroot}/%{_bindir}/$filename-%{maj_ver}
%endif
done

mkdir -p %{buildroot}%{_mandir}/man1
for f in %{buildroot}%{install_mandir}/man1/*; do
  filename=`basename $f`
  filename=${filename%.1}
%if %{with compat_build}
    # Move man pages to system install prefix.
    mv $f %{buildroot}%{_mandir}/man1/$filename-%{maj_ver}.1
%else
    # Create suffixed symlink.
    ln -s $filename.1 %{buildroot}%{_mandir}/man1/$filename-%{maj_ver}.1
%endif
done
rm -rf %{buildroot}%{install_mandir}

# As an exception, always keep llvm-config in the versioned prefix.
# The llvm-config in the default prefix will be managed by alternatives.
%if %{without compat_build}
rm %{buildroot}%{install_bindir}/llvm-config
mv %{buildroot}%{_bindir}/llvm-config %{buildroot}%{install_bindir}/llvm-config
%endif

# ghost presence for llvm-config, managed by alternatives.
touch %{buildroot}%{_bindir}/llvm-config-%{maj_ver}
%if %{without compat_build}
touch %{buildroot}%{_bindir}/llvm-config
%endif

%if %{with bundle_compat_lib}
install -m 0755 ../llvm-compat-libs/lib/libLLVM.so.%{compat_maj_ver}* %{buildroot}%{_libdir}
install -m 0755 ../llvm-compat-libs/lib/libclang.so.%{compat_maj_ver}* %{buildroot}%{_libdir}
install -m 0755 ../llvm-compat-libs/lib/libclang-cpp.so.%{compat_maj_ver}* %{buildroot}%{_libdir}
install -m 0755 ../llvm-compat-libs/lib/liblldb.so.%{compat_maj_ver}* %{buildroot}%{_libdir}
%endif
#endregion install

#region check
oreon_split_args=(
  "nodevel"
  "skip:%{_bindir}/llvm-config-%{maj_ver}"
  "skip:%{_bindir}/llvm-config"
  "skip:%{_bindir}/ld"
  "config:%{_sysconfdir}/ld.so.conf.d/%{pkg_name_llvm}-%{_arch}.conf"
  "opt:%{pkg_name_llvm}-googletest:%{install_libdir}/libLLVMTestingSupport.a"
  "opt:%{pkg_name_llvm}-googletest:%{_libdir}/libLLVMTestingSupport.a"
  "opt:%{pkg_name_llvm}-googletest:%{install_libdir}/libLLVMTestingAnnotations.a"
  "opt:%{pkg_name_llvm}-googletest:%{_libdir}/libLLVMTestingAnnotations.a"
  "opt:%{pkg_name_llvm}-googletest:%{install_libdir}/libllvm_gtest.a"
  "opt:%{pkg_name_llvm}-googletest:%{_libdir}/libllvm_gtest.a"
  "opt:%{pkg_name_llvm}-googletest:%{install_libdir}/libllvm_gtest_main.a"
  "opt:%{pkg_name_llvm}-googletest:%{_libdir}/libllvm_gtest_main.a"
  "opt:%{pkg_name_llvm}-googletest:%{install_includedir}/llvm-gtest"
  "opt:%{pkg_name_llvm}-googletest:%{_includedir}/llvm-gtest"
  "opt:%{pkg_name_llvm}-googletest:%{install_includedir}/llvm-gmock"
  "opt:%{pkg_name_llvm}-googletest:%{_includedir}/llvm-gmock"
  "opt:%{pkg_name_compiler_rt}:%{_prefix}/lib/clang/%{maj_ver}/bin/hwasan_symbolize"
  "opt:%{pkg_name_compiler_rt}:%{_prefix}/lib/clang/%{maj_ver}/include/fuzzer"
  "opt:%{pkg_name_compiler_rt}:%{_prefix}/lib/clang/%{maj_ver}/include/orc"
  "opt:%{pkg_name_compiler_rt}:%{_prefix}/lib/clang/%{maj_ver}/include/profile"
  "opt:%{pkg_name_compiler_rt}:%{_prefix}/lib/clang/%{maj_ver}/include/sanitizer"
  "opt:%{pkg_name_compiler_rt}:%{_prefix}/lib/clang/%{maj_ver}/include/xray"
  "opt:%{pkg_name_compiler_rt}:%{_prefix}/lib/clang/%{maj_ver}/share/*.txt"
  "opt:%{pkg_name_compiler_rt}:%{_prefix}/lib/clang/%{maj_ver}/lib/%{compiler_rt_triple}/libclang_rt.*"
  "opt:%{pkg_name_compiler_rt}:%{_prefix}/lib/clang/%{maj_ver}/lib/%{compiler_rt_triple}/clang_rt.crtbegin.o"
  "opt:%{pkg_name_compiler_rt}:%{_prefix}/lib/clang/%{maj_ver}/lib/%{compiler_rt_triple}/clang_rt.crtend.o"
  "opt:%{pkg_name_compiler_rt}:%{_prefix}/lib/clang/%{maj_ver}/lib/%{compiler_rt_triple}/liborc_rt.a"
  "opt:%{pkg_name_compiler_rt}:%{_prefix}/lib/clang/%{maj_ver}/lib/%{llvm_triple}"
  "opt:%{pkg_name_libomp}-devel:%{_prefix}/lib/clang/%{maj_ver}/include/omp.h"
  "opt:%{pkg_name_libomp}-devel:%{_prefix}/lib/clang/%{maj_ver}/include/ompx.h"
  "opt:%{pkg_name_libomp}-devel:%{_prefix}/lib/clang/%{maj_ver}/include/omp-tools.h"
  "opt:%{pkg_name_libomp}-devel:%{_prefix}/lib/clang/%{maj_ver}/include/ompt.h"
  "opt:%{pkg_name_libomp}-devel:%{_prefix}/lib/clang/%{maj_ver}/include/ompt-multiplex.h"
  "opt:%{pkg_name_libomp}-devel:%{install_libdir}/cmake/openmp"
  "opt:%{pkg_name_libomp}-devel:%{_libdir}/cmake/openmp"
  "opt:%{pkg_name_libomp}-devel:%{install_libdir}/libomptarget.so"
  "opt:%{pkg_name_libomp}-devel:%{_libdir}/libomptarget.so"
  "opt:%{pkg_name_libomp}-devel:%{install_libdir}/libLLVMOffload.so"
  "opt:%{pkg_name_libomp}-devel:%{_libdir}/libLLVMOffload.so"
  "opt:%{pkg_name_libomp}-devel:%{install_libdir}/LLVMOffloadKernelPerThreadDefaultStream.o"
  "opt:%{pkg_name_libomp}-devel:%{_libdir}/LLVMOffloadKernelPerThreadDefaultStream.o"
  "opt:%{pkg_name_libomp}-devel:%{install_libdir}/amdgcn-amd-amdhsa/libompdevice.a"
  "opt:%{pkg_name_libomp}-devel:%{_libdir}/amdgcn-amd-amdhsa/libompdevice.a"
  "opt:%{pkg_name_libomp}-devel:%{install_libdir}/amdgcn-amd-amdhsa/libomptarget-amdgpu.bc"
  "opt:%{pkg_name_libomp}-devel:%{_libdir}/amdgcn-amd-amdhsa/libomptarget-amdgpu.bc"
  "opt:%{pkg_name_libomp}-devel:%{install_libdir}/nvptx64-nvidia-cuda/libompdevice.a"
  "opt:%{pkg_name_libomp}-devel:%{_libdir}/nvptx64-nvidia-cuda/libompdevice.a"
  "opt:%{pkg_name_libomp}-devel:%{install_libdir}/nvptx64-nvidia-cuda/libomptarget-nvptx.bc"
  "opt:%{pkg_name_libomp}-devel:%{_libdir}/nvptx64-nvidia-cuda/libomptarget-nvptx.bc"
  "opt:%{pkg_name_libomp}-devel:%{install_includedir}/offload"
  "opt:%{pkg_name_libomp}-devel:%{_includedir}/offload"
  "opt:%{pkg_name_libcxxabi}-devel:%{_includedir}/c++/v1/cxxabi.h"
  "opt:%{pkg_name_libcxxabi}-devel:%{_includedir}/c++/v1/__cxxabi_config.h"
  "opt:%{pkg_name_libcxxabi}-devel:%{_libdir}/libc++abi.so"
  "opt:python%{python3_pkgversion}-lit:%{python3_sitelib}/lit"
  "opt:python%{python3_pkgversion}-lit:%{python3_sitelib}/lit-*-info"
  "opt:python%{python3_pkgversion}-lit:%{_bindir}/lit"
  "opt:%{pkg_name_llvm}:%{install_bindir}/dsymutil"
  "opt:%{pkg_name_llvm}:%{_bindir}/dsymutil-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/dsymutil"
  "opt:%{pkg_name_llvm}:%{install_bindir}/FileCheck"
  "opt:%{pkg_name_llvm}:%{_bindir}/FileCheck-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/FileCheck"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llc"
  "opt:%{pkg_name_llvm}:%{_bindir}/llc-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llc"
  "opt:%{pkg_name_llvm}:%{install_bindir}/lli"
  "opt:%{pkg_name_llvm}:%{_bindir}/lli-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/lli"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llubi"
  "opt:%{pkg_name_llvm}:%{_bindir}/llubi-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llubi"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-addr2line"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-addr2line-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-addr2line"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-ar"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-ar-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-ar"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-as"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-as-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-as"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-bcanalyzer"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-bcanalyzer-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-bcanalyzer"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-bitcode-strip"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-bitcode-strip-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-bitcode-strip"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-c-test"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-c-test-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-c-test"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-cas"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cas-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cas"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-cat"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cat-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cat"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-cfi-verify"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cfi-verify-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cfi-verify"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-cgdata"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cgdata-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cgdata"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-cov"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cov-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cov"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-ctxprof-util"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-ctxprof-util-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-ctxprof-util"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-cvtres"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cvtres-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cvtres"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-cxxdump"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cxxdump-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cxxdump"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-cxxfilt"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cxxfilt-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cxxfilt"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-cxxmap"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cxxmap-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-cxxmap"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-debuginfo-analyzer"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-debuginfo-analyzer-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-debuginfo-analyzer"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-debuginfod"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-debuginfod-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-debuginfod"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-debuginfod-find"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-debuginfod-find-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-debuginfod-find"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-diff"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-diff-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-diff"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-dis"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-dis-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-dis"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-dlltool"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-dlltool-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-dlltool"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-dwarfdump"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-dwarfdump-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-dwarfdump"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-dwarfutil"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-dwarfutil-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-dwarfutil"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-dwp"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-dwp-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-dwp"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-exegesis"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-exegesis-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-exegesis"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-extract"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-extract-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-extract"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-extract-bundle-entry"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-extract-bundle-entry-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-extract-bundle-entry"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-gpu-loader"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-gpu-loader-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-gpu-loader"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-gsymutil"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-gsymutil-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-gsymutil"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-ifs"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-ifs-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-ifs"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-install-name-tool"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-install-name-tool-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-install-name-tool"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-ir2vec"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-ir2vec-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-ir2vec"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-jitlink"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-jitlink-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-jitlink"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-jitlink-executor"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-jitlink-executor-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-jitlink-executor"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-lib"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-lib-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-lib"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-libtool-darwin"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-libtool-darwin-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-libtool-darwin"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-link"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-link-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-link"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-lipo"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-lipo-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-lipo"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-lto"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-lto-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-lto"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-lto2"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-lto2-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-lto2"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-mc"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-mc-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-mc"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-mca"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-mca-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-mca"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-ml"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-ml-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-ml"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-ml64"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-ml64-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-ml64"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-modextract"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-modextract-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-modextract"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-mt"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-mt-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-mt"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-nm"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-nm-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-nm"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-objcopy"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-objcopy-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-objcopy"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-objdump"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-objdump-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-objdump"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-offload-wrapper"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-offload-wrapper-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-offload-wrapper"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-offload-binary"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-offload-binary-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-offload-binary"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-opt-report"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-opt-report-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-opt-report"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-otool"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-otool-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-otool"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-pdbutil"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-pdbutil-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-pdbutil"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-PerfectShuffle"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-PerfectShuffle-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-PerfectShuffle"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-profdata"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-profdata-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-profdata"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-profgen"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-profgen-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-profgen"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-ranlib"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-ranlib-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-ranlib"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-rc"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-rc-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-rc"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-readelf"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-readelf-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-readelf"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-readobj"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-readobj-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-readobj"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-readtapi"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-readtapi-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-readtapi"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-reduce"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-reduce-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-reduce"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-remarkutil"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-remarkutil-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-remarkutil"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-rtdyld"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-rtdyld-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-rtdyld"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-size"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-size-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-size"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-split"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-split-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-split"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-stress"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-stress-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-stress"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-strings"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-strings-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-strings"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-strip"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-strip-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-strip"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-symbolizer"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-symbolizer-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-symbolizer"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-tblgen"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-tblgen-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-tblgen"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-tli-checker"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-tli-checker-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-tli-checker"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-undname"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-undname-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-undname"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-windres"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-windres-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-windres"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-xray"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-xray-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-xray"
  "opt:%{pkg_name_llvm}:%{install_bindir}/reduce-chunk-list"
  "opt:%{pkg_name_llvm}:%{_bindir}/reduce-chunk-list-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/reduce-chunk-list"
  "opt:%{pkg_name_llvm}:%{install_bindir}/obj2yaml"
  "opt:%{pkg_name_llvm}:%{_bindir}/obj2yaml-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/obj2yaml"
  "opt:%{pkg_name_llvm}:%{install_bindir}/opt"
  "opt:%{pkg_name_llvm}:%{_bindir}/opt-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/opt"
  "opt:%{pkg_name_llvm}:%{install_bindir}/sancov"
  "opt:%{pkg_name_llvm}:%{_bindir}/sancov-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/sancov"
  "opt:%{pkg_name_llvm}:%{install_bindir}/sanstats"
  "opt:%{pkg_name_llvm}:%{_bindir}/sanstats-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/sanstats"
  "opt:%{pkg_name_llvm}:%{install_bindir}/split-file"
  "opt:%{pkg_name_llvm}:%{_bindir}/split-file-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/split-file"
  "opt:%{pkg_name_llvm}:%{install_bindir}/UnicodeNameMappingGenerator"
  "opt:%{pkg_name_llvm}:%{_bindir}/UnicodeNameMappingGenerator-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/UnicodeNameMappingGenerator"
  "opt:%{pkg_name_llvm}:%{install_bindir}/verify-uselistorder"
  "opt:%{pkg_name_llvm}:%{_bindir}/verify-uselistorder-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/verify-uselistorder"
  "opt:%{pkg_name_llvm}:%{install_bindir}/yaml2obj"
  "opt:%{pkg_name_llvm}:%{_bindir}/yaml2obj-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/yaml2obj"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-sim"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-sim-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-sim"
  "opt:%{pkg_name_llvm}:%{install_bindir}/llvm-calc-occupancy"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-calc-occupancy-%{maj_ver}"
  "opt:%{pkg_name_llvm}:%{_bindir}/llvm-calc-occupancy"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/clang-tblgen-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/clang-tblgen.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/dsymutil-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/dsymutil.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/FileCheck-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/FileCheck.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/lit-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/lit.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llc-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llc.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/lldb-tblgen-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/lldb-tblgen.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/lli-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/lli.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llubi-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llubi.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-addr2line-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-addr2line.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-ar-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-ar.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-as-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-as.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-bcanalyzer-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-bcanalyzer.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-cgdata-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-cgdata.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-cov-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-cov.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-cxxfilt-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-cxxfilt.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-cxxmap-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-cxxmap.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-debuginfo-analyzer-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-debuginfo-analyzer.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-diff-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-diff.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-dis-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-dis.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-dwarfdump-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-dwarfdump.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-dwarfutil-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-dwarfutil.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-exegesis-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-exegesis.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-extract-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-extract.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-extract-bundle-entry-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-extract-bundle-entry.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-ifs-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-ifs.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-install-name-tool-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-install-name-tool.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-ir2vec-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-ir2vec.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-lib-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-lib.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-libtool-darwin-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-libtool-darwin.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-link-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-link.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-lipo-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-lipo.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-locstats-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-locstats.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-mc-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-mc.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-mca-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-mca.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-nm-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-nm.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-objcopy-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-objcopy.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-objdump-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-objdump.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-offload-binary-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-offload-binary.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-opt-report-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-opt-report.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-otool-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-otool.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-pdbutil-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-pdbutil.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-profdata-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-profdata.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-profgen-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-profgen.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-ranlib-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-ranlib.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-readelf-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-readelf.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-readobj-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-readobj.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-reduce-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-reduce.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-remarkutil-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-remarkutil.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-size-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-size.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-stress-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-stress.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-strings-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-strings.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-strip-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-strip.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-symbolizer-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-symbolizer.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-tblgen-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-tblgen.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-tli-checker-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-tli-checker.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/mlir-tblgen-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/mlir-tblgen.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/opt-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/opt.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/tblgen-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/tblgen.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-calc-occupancy-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-calc-occupancy.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-gsymutil-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}:%{_mandir}/man1/llvm-gsymutil.1*"
  "opt:%{pkg_name_llvm}:%{install_datadir}/opt-viewer"
  "opt:%{pkg_name_llvm}:%{_datadir}/opt-viewer"
  "opt:%{pkg_name_llvm}-libs:%{install_libdir}/libLLVM-%{maj_ver}%{?llvm_snapshot_version_suffix}.so"
  "opt:%{pkg_name_llvm}-libs:%{_libdir}/libLLVM-%{maj_ver}%{?llvm_snapshot_version_suffix}.so"
  "opt:%{pkg_name_llvm}-libs:%{install_libdir}/libLLVM.so.%{maj_ver}.%{min_ver}%{?llvm_snapshot_version_suffix}"
  "opt:%{pkg_name_llvm}-libs:%{_libdir}/libLLVM.so.%{maj_ver}.%{min_ver}%{?llvm_snapshot_version_suffix}"
  "opt:%{pkg_name_llvm}-libs:%{install_libdir}/libLTO.so*"
  "opt:%{pkg_name_llvm}-libs:%{_libdir}/libLTO.so*"
  "opt:%{pkg_name_llvm}-libs:%{install_libdir}/libRemarks.so*"
  "opt:%{pkg_name_llvm}-libs:%{_libdir}/libRemarks.so*"
  "opt:%{pkg_name_llvm}-libs:%{install_libdir}/LLVMgold.so"
  "opt:%{pkg_name_llvm}-libs:%{_libdir}/LLVMgold.so"
  "opt:%{pkg_name_llvm}-libs:%{_libdir}/bfd-plugins/LLVMgold.so"
  "opt:%{pkg_name_llvm}-libs:%{_sysconfdir}/ld.so.conf.d/%{pkg_name_llvm}-%{_arch}.conf"
%if %{with bundle_compat_lib}
  "opt:%{pkg_name_llvm}-libs:%{_libdir}/libLLVM.so.%{compat_maj_ver}*"
%endif
  "opt:devel:%{install_bindir}/llvm-config"
  "opt:devel:%{_mandir}/man1/llvm-config-%{maj_ver}.1*"
  "opt:devel:%{_mandir}/man1/llvm-config.1*"
  "opt:devel:%{install_includedir}/llvm"
  "opt:devel:%{_includedir}/llvm"
  "opt:devel:%{install_includedir}/llvm-c"
  "opt:devel:%{_includedir}/llvm-c"
  "opt:devel:%{install_libdir}/libLLVM.so"
  "opt:devel:%{_libdir}/libLLVM.so"
  "opt:devel:%{install_libdir}/cmake/llvm"
  "opt:devel:%{_libdir}/cmake/llvm"
  "opt:%{pkg_name_llvm}-doc:%{_pkgdocdir}/html/index.html"
  "opt:%{pkg_name_llvm}-static:%{install_libdir}/libLLVM*.a"
  "opt:%{pkg_name_llvm}-static:%{_libdir}/libLLVM*.a"
  "opt:%{pkg_name_llvm}-cmake-utils:%{install_datadir}/llvm-cmake"
  "opt:%{pkg_name_llvm}-cmake-utils:%{_datadir}/llvm-cmake"
  "opt:%{pkg_name_llvm}-test:%{install_bindir}/not"
  "opt:%{pkg_name_llvm}-test:%{_bindir}/not-%{maj_ver}"
  "opt:%{pkg_name_llvm}-test:%{_bindir}/not"
  "opt:%{pkg_name_llvm}-test:%{install_bindir}/count"
  "opt:%{pkg_name_llvm}-test:%{_bindir}/count-%{maj_ver}"
  "opt:%{pkg_name_llvm}-test:%{_bindir}/count"
  "opt:%{pkg_name_llvm}-test:%{install_bindir}/yaml-bench"
  "opt:%{pkg_name_llvm}-test:%{_bindir}/yaml-bench-%{maj_ver}"
  "opt:%{pkg_name_llvm}-test:%{_bindir}/yaml-bench"
  "opt:%{pkg_name_llvm}-test:%{install_bindir}/lli-child-target"
  "opt:%{pkg_name_llvm}-test:%{_bindir}/lli-child-target-%{maj_ver}"
  "opt:%{pkg_name_llvm}-test:%{_bindir}/lli-child-target"
  "opt:%{pkg_name_llvm}-test:%{install_bindir}/llvm-isel-fuzzer"
  "opt:%{pkg_name_llvm}-test:%{_bindir}/llvm-isel-fuzzer-%{maj_ver}"
  "opt:%{pkg_name_llvm}-test:%{_bindir}/llvm-isel-fuzzer"
  "opt:%{pkg_name_llvm}-test:%{install_bindir}/llvm-opt-fuzzer"
  "opt:%{pkg_name_llvm}-test:%{_bindir}/llvm-opt-fuzzer-%{maj_ver}"
  "opt:%{pkg_name_llvm}-test:%{_bindir}/llvm-opt-fuzzer"
  "opt:%{pkg_name_llvm}-test:%{install_bindir}/llvm-test-mustache-spec"
  "opt:%{pkg_name_llvm}-test:%{_bindir}/llvm-test-mustache-spec-%{maj_ver}"
  "opt:%{pkg_name_llvm}-test:%{_bindir}/llvm-test-mustache-spec"
  "opt:%{pkg_name_llvm}-test:%{_mandir}/man1/llvm-test-mustache-spec-%{maj_ver}.1*"
  "opt:%{pkg_name_llvm}-test:%{_mandir}/man1/llvm-test-mustache-spec.1*"
  "opt:%{pkg_name_llvm}-build-stats:%{_datadir}/.ninja_log"
  "opt:%{pkg_name_clang}:%{_bindir}/cc"
  "opt:%{pkg_name_clang}:%{install_bindir}/clang"
  "opt:%{pkg_name_clang}:%{_bindir}/clang-%{maj_ver}"
  "opt:%{pkg_name_clang}:%{_bindir}/clang"
  "opt:%{pkg_name_clang}:%{install_bindir}/clang++"
  "opt:%{pkg_name_clang}:%{_bindir}/clang++-%{maj_ver}"
  "opt:%{pkg_name_clang}:%{_bindir}/clang++"
  "opt:%{pkg_name_clang}:%{install_bindir}/clang-cl"
  "opt:%{pkg_name_clang}:%{_bindir}/clang-cl-%{maj_ver}"
  "opt:%{pkg_name_clang}:%{_bindir}/clang-cl"
  "opt:%{pkg_name_clang}:%{install_bindir}/clang-cpp"
  "opt:%{pkg_name_clang}:%{_bindir}/clang-cpp-%{maj_ver}"
  "opt:%{pkg_name_clang}:%{_bindir}/clang-cpp"
  "opt:%{pkg_name_clang}:%{install_bindir}/clang-scan-deps"
  "opt:%{pkg_name_clang}:%{_bindir}/clang-scan-deps-%{maj_ver}"
  "opt:%{pkg_name_clang}:%{_bindir}/clang-scan-deps"
  "opt:%{pkg_name_clang}:%{install_bindir}/clang-dxc"
  "opt:%{pkg_name_clang}:%{_bindir}/clang-dxc-%{maj_ver}"
  "opt:%{pkg_name_clang}:%{_bindir}/clang-dxc"
  "opt:%{pkg_name_clang}:%{install_bindir}/clang-%{maj_ver}"
  "opt:%{pkg_name_clang}:%{_mandir}/man1/clang-%{maj_ver}.1*"
  "opt:%{pkg_name_clang}:%{_mandir}/man1/clang.1*"
  "opt:%{pkg_name_clang}:%{_mandir}/man1/clang++-%{maj_ver}.1*"
  "opt:%{pkg_name_clang}:%{_mandir}/man1/clang++.1*"
  "opt:%{pkg_name_clang}:%{install_datadir}/llvm-pgo.profdata"
  "opt:%{pkg_name_clang}:%{_datadir}/llvm-pgo.profdata"
  "opt:%{pkg_name_clang}-libs:%{_prefix}/lib/clang/%{maj_ver}/include/*"
  "opt:%{pkg_name_clang}-libs:%{install_libdir}/libclang.so.%{maj_ver}*"
  "opt:%{pkg_name_clang}-libs:%{_libdir}/libclang.so.%{maj_ver}*"
  "opt:%{pkg_name_clang}-libs:%{install_libdir}/libclang-cpp.so.%{maj_ver}*"
  "opt:%{pkg_name_clang}-libs:%{_libdir}/libclang-cpp.so.%{maj_ver}*"
%if %{with bundle_compat_lib}
  "opt:%{pkg_name_clang}-libs:%{_libdir}/libclang.so.%{compat_maj_ver}*"
  "opt:%{pkg_name_clang}-libs:%{_libdir}/libclang-cpp.so.%{compat_maj_ver}*"
%endif
  "opt:%{pkg_name_clang}-libs:%{_sysconfdir}/%{pkg_name_clang}/%{_target_platform}-clang.cfg"
  "opt:%{pkg_name_clang}-libs:%{_sysconfdir}/%{pkg_name_clang}/%{_target_platform}-clang++.cfg"
  "opt:%{pkg_name_clang}-libs:%{_sysconfdir}/%{pkg_name_clang}/i386-redhat-linux-gnu-clang.cfg"
  "opt:%{pkg_name_clang}-libs:%{_sysconfdir}/%{pkg_name_clang}/i386-redhat-linux-gnu-clang++.cfg"
  "opt:%{pkg_name_clang}-devel:%{install_libdir}/cmake/clang"
  "opt:%{pkg_name_clang}-devel:%{_libdir}/cmake/clang"
  "opt:%{pkg_name_clang}-devel:%{install_libdir}/libclang-cpp.so"
  "opt:%{pkg_name_clang}-devel:%{_libdir}/libclang-cpp.so"
  "opt:%{pkg_name_clang}-devel:%{install_libdir}/libclang.so"
  "opt:%{pkg_name_clang}-devel:%{_libdir}/libclang.so"
  "opt:%{pkg_name_clang}-devel:%{install_includedir}/clang"
  "opt:%{pkg_name_clang}-devel:%{_includedir}/clang"
  "opt:%{pkg_name_clang}-devel:%{install_includedir}/clang-c"
  "opt:%{pkg_name_clang}-devel:%{_includedir}/clang-c"
  "opt:%{pkg_name_clang}-devel:%{install_bindir}/clang-tblgen"
  "opt:%{pkg_name_clang}-devel:%{_bindir}/clang-tblgen-%{maj_ver}"
  "opt:%{pkg_name_clang}-devel:%{_bindir}/clang-tblgen"
  "opt:%{pkg_name_clang}-resource-filesystem:%{_rpmmacrodir}/macros.%{pkg_name_clang}"
  "opt:%{pkg_name_clang}-analyzer:%{install_bindir}/scan-view"
  "opt:%{pkg_name_clang}-analyzer:%{_bindir}/scan-view-%{maj_ver}"
  "opt:%{pkg_name_clang}-analyzer:%{_bindir}/scan-view"
  "opt:%{pkg_name_clang}-analyzer:%{install_bindir}/scan-build"
  "opt:%{pkg_name_clang}-analyzer:%{_bindir}/scan-build-%{maj_ver}"
  "opt:%{pkg_name_clang}-analyzer:%{_bindir}/scan-build"
  "opt:%{pkg_name_clang}-analyzer:%{install_bindir}/analyze-build"
  "opt:%{pkg_name_clang}-analyzer:%{_bindir}/analyze-build-%{maj_ver}"
  "opt:%{pkg_name_clang}-analyzer:%{_bindir}/analyze-build"
  "opt:%{pkg_name_clang}-analyzer:%{install_bindir}/intercept-build"
  "opt:%{pkg_name_clang}-analyzer:%{_bindir}/intercept-build-%{maj_ver}"
  "opt:%{pkg_name_clang}-analyzer:%{_bindir}/intercept-build"
  "opt:%{pkg_name_clang}-analyzer:%{install_libexecdir}/ccc-analyzer"
  "opt:%{pkg_name_clang}-analyzer:%{_libexecdir}/ccc-analyzer"
  "opt:%{pkg_name_clang}-analyzer:%{install_libexecdir}/c++-analyzer"
  "opt:%{pkg_name_clang}-analyzer:%{_libexecdir}/c++-analyzer"
  "opt:%{pkg_name_clang}-analyzer:%{install_libexecdir}/analyze-c++"
  "opt:%{pkg_name_clang}-analyzer:%{_libexecdir}/analyze-c++"
  "opt:%{pkg_name_clang}-analyzer:%{install_libexecdir}/analyze-cc"
  "opt:%{pkg_name_clang}-analyzer:%{_libexecdir}/analyze-cc"
  "opt:%{pkg_name_clang}-analyzer:%{install_libexecdir}/intercept-c++"
  "opt:%{pkg_name_clang}-analyzer:%{_libexecdir}/intercept-c++"
  "opt:%{pkg_name_clang}-analyzer:%{install_libexecdir}/intercept-cc"
  "opt:%{pkg_name_clang}-analyzer:%{_libexecdir}/intercept-cc"
  "opt:%{pkg_name_clang}-analyzer:%{install_datadir}/scan-view"
  "opt:%{pkg_name_clang}-analyzer:%{_datadir}/scan-view"
  "opt:%{pkg_name_clang}-analyzer:%{install_datadir}/scan-build"
  "opt:%{pkg_name_clang}-analyzer:%{_datadir}/scan-build"
  "opt:%{pkg_name_clang}-analyzer:%{_mandir}/man1/scan-build-%{maj_ver}.1*"
  "opt:%{pkg_name_clang}-analyzer:%{_mandir}/man1/scan-build.1*"
  "opt:%{pkg_name_clang}-analyzer:%{install_bindir}/scan-build-py"
  "opt:%{pkg_name_clang}-analyzer:%{_bindir}/scan-build-py-%{maj_ver}"
  "opt:%{pkg_name_clang}-analyzer:%{_bindir}/scan-build-py"
  "opt:%{pkg_name_clang}-analyzer:%{python3_sitelib}/libear"
  "opt:%{pkg_name_clang}-analyzer:%{python3_sitelib}/libscanbuild"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/amdgpu-arch"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/amdgpu-arch-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/amdgpu-arch"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-apply-replacements"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-apply-replacements-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-apply-replacements"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-change-namespace"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-change-namespace-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-change-namespace"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-check"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-check-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-check"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-doc"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-doc-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-doc"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-extdef-mapping"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-extdef-mapping-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-extdef-mapping"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-format"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-format-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-format"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-include-cleaner"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-include-cleaner-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-include-cleaner"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-include-fixer"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-include-fixer-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-include-fixer"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-installapi"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-installapi-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-installapi"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-move"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-move-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-move"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-offload-bundler"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-offload-bundler-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-offload-bundler"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-offload-packager"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-offload-packager-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-offload-packager"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-linker-wrapper"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-linker-wrapper-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-linker-wrapper"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-nvlink-wrapper"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-nvlink-wrapper-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-nvlink-wrapper"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-query"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-query-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-query"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-refactor"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-refactor-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-refactor"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-reorder-fields"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-reorder-fields-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-reorder-fields"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-repl"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-repl-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-repl"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-ssaf-analyzer"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-ssaf-analyzer-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-ssaf-analyzer"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-ssaf-format"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-ssaf-format-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-ssaf-format"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-ssaf-linker"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-ssaf-linker-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-ssaf-linker"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-sycl-linker"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-sycl-linker-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-sycl-linker"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-tidy"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-tidy-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-tidy"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clangd"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clangd-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clangd"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/diagtool"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/diagtool-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/diagtool"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/hmaptool"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/hmaptool-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/hmaptool"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/nvptx-arch"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/nvptx-arch-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/nvptx-arch"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/pp-trace"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/pp-trace-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/pp-trace"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/c-index-test"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/c-index-test-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/c-index-test"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/find-all-symbols"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/find-all-symbols-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/find-all-symbols"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/modularize"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/modularize-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/modularize"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-format-diff"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-format-diff-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-format-diff"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/run-clang-tidy"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/run-clang-tidy-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/run-clang-tidy"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/offload-arch"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/offload-arch-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/offload-arch"
  "opt:%{pkg_name_clang}-tools-extra:%{install_bindir}/clang-ssaf-src-edit-merge"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-ssaf-src-edit-merge-%{maj_ver}"
  "opt:%{pkg_name_clang}-tools-extra:%{_bindir}/clang-ssaf-src-edit-merge"
  "opt:%{pkg_name_clang}-tools-extra:%{_emacs_sitestartdir}/clang-format.el"
  "opt:%{pkg_name_clang}-tools-extra:%{_emacs_sitestartdir}/clang-include-fixer.el"
  "opt:%{pkg_name_clang}-tools-extra:%{_mandir}/man1/diagtool-%{maj_ver}.1*"
  "opt:%{pkg_name_clang}-tools-extra:%{_mandir}/man1/diagtool.1*"
  "opt:%{pkg_name_clang}-tools-extra:%{_mandir}/man1/extraclangtools-%{maj_ver}.1*"
  "opt:%{pkg_name_clang}-tools-extra:%{_mandir}/man1/extraclangtools.1*"
  "opt:%{pkg_name_clang}-tools-extra:%{install_datadir}/clang/clang-format.py*"
  "opt:%{pkg_name_clang}-tools-extra:%{_datadir}/clang/clang-format.py*"
  "opt:%{pkg_name_clang}-tools-extra:%{install_datadir}/clang/clang-format-diff.py*"
  "opt:%{pkg_name_clang}-tools-extra:%{_datadir}/clang/clang-format-diff.py*"
  "opt:%{pkg_name_clang}-tools-extra:%{install_datadir}/clang/clang-include-fixer.py*"
  "opt:%{pkg_name_clang}-tools-extra:%{_datadir}/clang/clang-include-fixer.py*"
  "opt:%{pkg_name_clang}-tools-extra:%{install_datadir}/clang/clang-tidy-diff.py*"
  "opt:%{pkg_name_clang}-tools-extra:%{_datadir}/clang/clang-tidy-diff.py*"
  "opt:%{pkg_name_clang}-tools-extra:%{install_datadir}/clang/run-find-all-symbols.py*"
  "opt:%{pkg_name_clang}-tools-extra:%{_datadir}/clang/run-find-all-symbols.py*"
  "opt:%{pkg_name_clang}-tools-extra:%{install_datadir}/clang-doc/*"
  "opt:%{pkg_name_clang}-tools-extra:%{_datadir}/clang-doc/*"
  "opt:%{pkg_name_clang}-tools-extra-devel:%{install_includedir}/clang-tidy"
  "opt:%{pkg_name_clang}-tools-extra-devel:%{_includedir}/clang-tidy"
  "opt:git-clang-format%{pkg_suffix}:%{install_bindir}/git-clang-format"
  "opt:git-clang-format%{pkg_suffix}:%{_bindir}/git-clang-format-%{maj_ver}"
  "opt:git-clang-format%{pkg_suffix}:%{_bindir}/git-clang-format"
  "opt:python%{python3_pkgversion}-%{pkg_name_clang}:%{install_prefix}/lib/python%{python3_version}/site-packages/clang"
  "opt:python%{python3_pkgversion}-%{pkg_name_clang}:%{python3_sitelib}/clang"
  "opt:%{pkg_name_libomp}:%{install_libdir}/libomp.so"
  "opt:%{pkg_name_libomp}:%{_libdir}/libomp.so"
  "opt:%{pkg_name_libomp}:%{install_libdir}/libompd.so"
  "opt:%{pkg_name_libomp}:%{_libdir}/libompd.so"
  "opt:%{pkg_name_libomp}:%{install_libdir}/libarcher.so"
  "opt:%{pkg_name_libomp}:%{_libdir}/libarcher.so"
  "opt:%{pkg_name_libomp}:%{install_libdir}/libomptarget.so.*"
  "opt:%{pkg_name_libomp}:%{_libdir}/libomptarget.so.*"
  "opt:%{pkg_name_libomp}:%{install_libdir}/libLLVMOffload.so.*"
  "opt:%{pkg_name_libomp}:%{_libdir}/libLLVMOffload.so.*"
  "opt:%{pkg_name_libomp}:%{install_libdir}/libLLVMOffloadKernel.so.*"
  "opt:%{pkg_name_libomp}:%{_libdir}/libLLVMOffloadKernel.so.*"
  "opt:%{pkg_name_lld}:%{install_bindir}/lld"
  "opt:%{pkg_name_lld}:%{_bindir}/lld-%{maj_ver}"
  "opt:%{pkg_name_lld}:%{_bindir}/lld"
  "opt:%{pkg_name_lld}:%{install_bindir}/lld-link"
  "opt:%{pkg_name_lld}:%{_bindir}/lld-link-%{maj_ver}"
  "opt:%{pkg_name_lld}:%{_bindir}/lld-link"
  "opt:%{pkg_name_lld}:%{install_bindir}/ld.lld"
  "opt:%{pkg_name_lld}:%{_bindir}/ld.lld-%{maj_ver}"
  "opt:%{pkg_name_lld}:%{_bindir}/ld.lld"
  "opt:%{pkg_name_lld}:%{install_bindir}/ld64.lld"
  "opt:%{pkg_name_lld}:%{_bindir}/ld64.lld-%{maj_ver}"
  "opt:%{pkg_name_lld}:%{_bindir}/ld64.lld"
  "opt:%{pkg_name_lld}:%{install_bindir}/wasm-ld"
  "opt:%{pkg_name_lld}:%{_bindir}/wasm-ld-%{maj_ver}"
  "opt:%{pkg_name_lld}:%{_bindir}/wasm-ld"
  "opt:%{pkg_name_lld}:%{_mandir}/man1/ld.lld-%{maj_ver}.1*"
  "opt:%{pkg_name_lld}:%{_mandir}/man1/ld.lld.1*"
  "opt:%{pkg_name_lld}-devel:%{install_includedir}/lld"
  "opt:%{pkg_name_lld}-devel:%{_includedir}/lld"
  "opt:%{pkg_name_lld}-devel:%{install_libdir}/liblldCOFF.so"
  "opt:%{pkg_name_lld}-devel:%{_libdir}/liblldCOFF.so"
  "opt:%{pkg_name_lld}-devel:%{install_libdir}/liblldCommon.so"
  "opt:%{pkg_name_lld}-devel:%{_libdir}/liblldCommon.so"
  "opt:%{pkg_name_lld}-devel:%{install_libdir}/liblldELF.so"
  "opt:%{pkg_name_lld}-devel:%{_libdir}/liblldELF.so"
  "opt:%{pkg_name_lld}-devel:%{install_libdir}/liblldMachO.so"
  "opt:%{pkg_name_lld}-devel:%{_libdir}/liblldMachO.so"
  "opt:%{pkg_name_lld}-devel:%{install_libdir}/liblldMinGW.so"
  "opt:%{pkg_name_lld}-devel:%{_libdir}/liblldMinGW.so"
  "opt:%{pkg_name_lld}-devel:%{install_libdir}/liblldWasm.so"
  "opt:%{pkg_name_lld}-devel:%{_libdir}/liblldWasm.so"
  "opt:%{pkg_name_lld}-devel:%{install_libdir}/cmake/lld"
  "opt:%{pkg_name_lld}-devel:%{_libdir}/cmake/lld"
  "opt:%{pkg_name_lld}-libs:%{install_libdir}/liblldCOFF.so.*"
  "opt:%{pkg_name_lld}-libs:%{_libdir}/liblldCOFF.so.*"
  "opt:%{pkg_name_lld}-libs:%{install_libdir}/liblldCommon.so.*"
  "opt:%{pkg_name_lld}-libs:%{_libdir}/liblldCommon.so.*"
  "opt:%{pkg_name_lld}-libs:%{install_libdir}/liblldELF.so.*"
  "opt:%{pkg_name_lld}-libs:%{_libdir}/liblldELF.so.*"
  "opt:%{pkg_name_lld}-libs:%{install_libdir}/liblldMachO.so.*"
  "opt:%{pkg_name_lld}-libs:%{_libdir}/liblldMachO.so.*"
  "opt:%{pkg_name_lld}-libs:%{install_libdir}/liblldMinGW.so.*"
  "opt:%{pkg_name_lld}-libs:%{_libdir}/liblldMinGW.so.*"
  "opt:%{pkg_name_lld}-libs:%{install_libdir}/liblldWasm.so.*"
  "opt:%{pkg_name_lld}-libs:%{_libdir}/liblldWasm.so.*"
  "opt:%{pkg_name_lldb}:%{install_bindir}/lldb"
  "opt:%{pkg_name_lldb}:%{_bindir}/lldb-%{maj_ver}"
  "opt:%{pkg_name_lldb}:%{_bindir}/lldb"
  "opt:%{pkg_name_lldb}:%{install_bindir}/lldb-argdumper"
  "opt:%{pkg_name_lldb}:%{_bindir}/lldb-argdumper-%{maj_ver}"
  "opt:%{pkg_name_lldb}:%{_bindir}/lldb-argdumper"
  "opt:%{pkg_name_lldb}:%{install_bindir}/lldb-dap"
  "opt:%{pkg_name_lldb}:%{_bindir}/lldb-dap-%{maj_ver}"
  "opt:%{pkg_name_lldb}:%{_bindir}/lldb-dap"
  "opt:%{pkg_name_lldb}:%{install_bindir}/lldb-instr"
  "opt:%{pkg_name_lldb}:%{_bindir}/lldb-instr-%{maj_ver}"
  "opt:%{pkg_name_lldb}:%{_bindir}/lldb-instr"
  "opt:%{pkg_name_lldb}:%{install_bindir}/lldb-mcp"
  "opt:%{pkg_name_lldb}:%{_bindir}/lldb-mcp-%{maj_ver}"
  "opt:%{pkg_name_lldb}:%{_bindir}/lldb-mcp"
  "opt:%{pkg_name_lldb}:%{install_bindir}/lldb-server"
  "opt:%{pkg_name_lldb}:%{_bindir}/lldb-server-%{maj_ver}"
  "opt:%{pkg_name_lldb}:%{_bindir}/lldb-server"
  "opt:%{pkg_name_lldb}:%{install_libdir}/liblldb*.so"
  "opt:%{pkg_name_lldb}:%{_libdir}/liblldb*.so"
  "opt:%{pkg_name_lldb}:%{install_libdir}/liblldb.so.*"
  "opt:%{pkg_name_lldb}:%{_libdir}/liblldb.so.*"
  "opt:%{pkg_name_lldb}:%{install_libdir}/liblldbIntelFeatures.so.*"
  "opt:%{pkg_name_lldb}:%{_libdir}/liblldbIntelFeatures.so.*"
  "opt:%{pkg_name_lldb}:%{_mandir}/man1/lldb-server-%{maj_ver}.1*"
  "opt:%{pkg_name_lldb}:%{_mandir}/man1/lldb-server.1*"
  "opt:%{pkg_name_lldb}:%{_mandir}/man1/lldb-%{maj_ver}.1*"
  "opt:%{pkg_name_lldb}:%{_mandir}/man1/lldb.1*"
%if %{with bundle_compat_lib}
  "opt:%{pkg_name_lldb}:%{_libdir}/liblldb.so.%{compat_maj_ver}*"
%endif
  "opt:%{pkg_name_lldb}-devel:%{install_includedir}/lldb"
  "opt:%{pkg_name_lldb}-devel:%{_includedir}/lldb"
  "opt:%{pkg_name_lldb}-devel:%{install_bindir}/lldb-tblgen"
  "opt:%{pkg_name_lldb}-devel:%{_bindir}/lldb-tblgen-%{maj_ver}"
  "opt:%{pkg_name_lldb}-devel:%{_bindir}/lldb-tblgen"
  "opt:%{pkg_name_lldb}-devel:%{install_bindir}/yaml2macho-core"
  "opt:%{pkg_name_lldb}-devel:%{_bindir}/yaml2macho-core-%{maj_ver}"
  "opt:%{pkg_name_lldb}-devel:%{_bindir}/yaml2macho-core"
  "opt:python%{python3_pkgversion}-lldb:%{python3_sitearch}/lldb"
  "opt:%{pkg_name_mlir}:%{install_libdir}/libMLIR*.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}:%{_libdir}/libMLIR*.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}:%{install_libdir}/libmlir_apfloat_wrappers.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}:%{_libdir}/libmlir_apfloat_wrappers.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}:%{install_libdir}/libmlir_arm_runner_utils.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}:%{_libdir}/libmlir_arm_runner_utils.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}:%{install_libdir}/libmlir_arm_sme_abi_stubs.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}:%{_libdir}/libmlir_arm_sme_abi_stubs.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}:%{install_libdir}/libmlir_async_runtime.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}:%{_libdir}/libmlir_async_runtime.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}:%{install_libdir}/libmlir_c_runner_utils.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}:%{_libdir}/libmlir_c_runner_utils.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}:%{install_libdir}/libmlir_float16_utils.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}:%{_libdir}/libmlir_float16_utils.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}:%{install_libdir}/libmlir_runner_utils.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}:%{_libdir}/libmlir_runner_utils.so.%{maj_ver}*"
  "opt:%{pkg_name_mlir}-static:%{install_libdir}/libMLIR*.a"
  "opt:%{pkg_name_mlir}-static:%{_libdir}/libMLIR*.a"
  "opt:%{pkg_name_mlir}-devel:%{install_bindir}/mlir-irdl-to-cpp"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-irdl-to-cpp-%{maj_ver}"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-irdl-to-cpp"
  "opt:%{pkg_name_mlir}-devel:%{install_bindir}/mlir-linalg-ods-yaml-gen"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-linalg-ods-yaml-gen-%{maj_ver}"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-linalg-ods-yaml-gen"
  "opt:%{pkg_name_mlir}-devel:%{install_bindir}/mlir-lsp-server"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-lsp-server-%{maj_ver}"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-lsp-server"
  "opt:%{pkg_name_mlir}-devel:%{install_bindir}/mlir-opt"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-opt-%{maj_ver}"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-opt"
  "opt:%{pkg_name_mlir}-devel:%{install_bindir}/mlir-pdll"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-pdll-%{maj_ver}"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-pdll"
  "opt:%{pkg_name_mlir}-devel:%{install_bindir}/mlir-pdll-lsp-server"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-pdll-lsp-server-%{maj_ver}"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-pdll-lsp-server"
  "opt:%{pkg_name_mlir}-devel:%{install_bindir}/mlir-query"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-query-%{maj_ver}"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-query"
  "opt:%{pkg_name_mlir}-devel:%{install_bindir}/mlir-reduce"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-reduce-%{maj_ver}"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-reduce"
  "opt:%{pkg_name_mlir}-devel:%{install_bindir}/mlir-rewrite"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-rewrite-%{maj_ver}"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-rewrite"
  "opt:%{pkg_name_mlir}-devel:%{install_bindir}/mlir-src-sharder"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-src-sharder-%{maj_ver}"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-src-sharder"
  "opt:%{pkg_name_mlir}-devel:%{install_bindir}/mlir-tblgen"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-tblgen-%{maj_ver}"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-tblgen"
  "opt:%{pkg_name_mlir}-devel:%{install_bindir}/mlir-translate"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-translate-%{maj_ver}"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-translate"
  "opt:%{pkg_name_mlir}-devel:%{install_bindir}/tblgen-lsp-server"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/tblgen-lsp-server-%{maj_ver}"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/tblgen-lsp-server"
  "opt:%{pkg_name_mlir}-devel:%{install_bindir}/tblgen-to-irdl"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/tblgen-to-irdl-%{maj_ver}"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/tblgen-to-irdl"
  "opt:%{pkg_name_mlir}-devel:%{install_bindir}/mlir-runner"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-runner-%{maj_ver}"
  "opt:%{pkg_name_mlir}-devel:%{_bindir}/mlir-runner"
  "opt:%{pkg_name_mlir}-devel:%{install_includedir}/mlir"
  "opt:%{pkg_name_mlir}-devel:%{_includedir}/mlir"
  "opt:%{pkg_name_mlir}-devel:%{install_includedir}/mlir-c"
  "opt:%{pkg_name_mlir}-devel:%{_includedir}/mlir-c"
  "opt:%{pkg_name_mlir}-devel:%{install_libdir}/cmake/mlir"
  "opt:%{pkg_name_mlir}-devel:%{_libdir}/cmake/mlir"
  "opt:%{pkg_name_mlir}-devel:%{install_libdir}/libMLIR*.so"
  "opt:%{pkg_name_mlir}-devel:%{_libdir}/libMLIR*.so"
  "opt:%{pkg_name_mlir}-devel:%{install_libdir}/libmlir_apfloat_wrappers.so"
  "opt:%{pkg_name_mlir}-devel:%{_libdir}/libmlir_apfloat_wrappers.so"
  "opt:%{pkg_name_mlir}-devel:%{install_libdir}/libmlir_arm_runner_utils.so"
  "opt:%{pkg_name_mlir}-devel:%{_libdir}/libmlir_arm_runner_utils.so"
  "opt:%{pkg_name_mlir}-devel:%{install_libdir}/libmlir_arm_sme_abi_stubs.so"
  "opt:%{pkg_name_mlir}-devel:%{_libdir}/libmlir_arm_sme_abi_stubs.so"
  "opt:%{pkg_name_mlir}-devel:%{install_libdir}/libmlir_async_runtime.so"
  "opt:%{pkg_name_mlir}-devel:%{_libdir}/libmlir_async_runtime.so"
  "opt:%{pkg_name_mlir}-devel:%{install_libdir}/libmlir_c_runner_utils.so"
  "opt:%{pkg_name_mlir}-devel:%{_libdir}/libmlir_c_runner_utils.so"
  "opt:%{pkg_name_mlir}-devel:%{install_libdir}/libmlir_float16_utils.so"
  "opt:%{pkg_name_mlir}-devel:%{_libdir}/libmlir_float16_utils.so"
  "opt:%{pkg_name_mlir}-devel:%{install_libdir}/libmlir_runner_utils.so"
  "opt:%{pkg_name_mlir}-devel:%{_libdir}/libmlir_runner_utils.so"
  "opt:python%{python3_pkgversion}-%{pkg_name_mlir}:%{python3_sitearch}/mlir"
  "opt:%{pkg_name_flang}:%{_mandir}/man1/flang-%{maj_ver}.1*"
  "opt:%{pkg_name_flang}:%{_mandir}/man1/flang.1*"
  "opt:%{pkg_name_flang}:%{install_bindir}/tco"
  "opt:%{pkg_name_flang}:%{_bindir}/tco-%{maj_ver}"
  "opt:%{pkg_name_flang}:%{_bindir}/tco"
  "opt:%{pkg_name_flang}:%{install_bindir}/bbc"
  "opt:%{pkg_name_flang}:%{_bindir}/bbc-%{maj_ver}"
  "opt:%{pkg_name_flang}:%{_bindir}/bbc"
  "opt:%{pkg_name_flang}:%{install_bindir}/fir-opt"
  "opt:%{pkg_name_flang}:%{_bindir}/fir-opt-%{maj_ver}"
  "opt:%{pkg_name_flang}:%{_bindir}/fir-opt"
  "opt:%{pkg_name_flang}:%{install_bindir}/fir-lsp-server"
  "opt:%{pkg_name_flang}:%{_bindir}/fir-lsp-server-%{maj_ver}"
  "opt:%{pkg_name_flang}:%{_bindir}/fir-lsp-server"
  "opt:%{pkg_name_flang}:%{install_bindir}/flang"
  "opt:%{pkg_name_flang}:%{_bindir}/flang-%{maj_ver}"
  "opt:%{pkg_name_flang}:%{_bindir}/flang"
  "opt:%{pkg_name_flang}:%{install_bindir}/flang-new"
  "opt:%{pkg_name_flang}:%{_bindir}/flang-new-%{maj_ver}"
  "opt:%{pkg_name_flang}:%{_bindir}/flang-new"
  "opt:%{pkg_name_flang}:%{install_bindir}/flang-%{maj_ver}"
  "opt:%{pkg_name_flang}:%{_prefix}/lib/clang/%{maj_ver}/finclude/flang/%{llvm_triple}/*.mod"
  "opt:%{pkg_name_flang}:%{_prefix}/lib/clang/%{maj_ver}/finclude/flang/%{llvm_triple}/omp_lib.h"
  "opt:%{pkg_name_flang}:%{_sysconfdir}/%{pkg_name_clang}/%{_target_platform}-flang.cfg"
  "opt:%{pkg_name_flang}:%{_sysconfdir}/%{pkg_name_clang}/i386-redhat-linux-gnu-flang.cfg"
  "opt:%{pkg_name_flang}:%{_prefix}/lib/clang/%{maj_ver}/include/ISO_Fortran_binding.h"
  "opt:%{pkg_name_flang}-runtime:%{_libdir}/libflang_rt.runtime.a"
  "opt:%{pkg_name_flang}-runtime:%{_libdir}/libflang_rt.runtime.so"
  "opt:%{pkg_name_libclc}:%{_prefix}/lib/clang/%{maj_ver}/lib/amdgcn-amd-amdhsa-llvm/libclc.bc"
  "opt:%{pkg_name_libclc}:%{_prefix}/lib/clang/%{maj_ver}/lib/amdgcn-amd-amdhsa-llvm/libclc.a"
  "opt:%{pkg_name_libclc}:%{_prefix}/lib/clang/%{maj_ver}/lib/nvptx64-nvidia-cuda/libclc.bc"
  "opt:%{pkg_name_libclc}:%{_prefix}/lib/clang/%{maj_ver}/lib/nvptx64-nvidia-cuda/libclc.a"
  "opt:%{pkg_name_libclc}-spirv:%{_prefix}/lib/clang/%{maj_ver}/lib/spirv32-unknown-unknown/libclc.spv"
  "opt:%{pkg_name_libclc}-spirv:%{_prefix}/lib/clang/%{maj_ver}/lib/spirv32-unknown-unknown/libclc.a"
  "opt:%{pkg_name_libclc}-spirv:%{_prefix}/lib/clang/%{maj_ver}/lib/spirv64-unknown-unknown/libclc.spv"
  "opt:%{pkg_name_libclc}-spirv:%{_prefix}/lib/clang/%{maj_ver}/lib/spirv64-unknown-unknown/libclc.a"
  "opt:%{pkg_name_libcxx}:%{_libdir}/libc++.so.*"
  "opt:%{pkg_name_libcxx}-devel:%{_includedir}/c++"
  "opt:%{pkg_name_libcxx}-devel:%{_libdir}/libc++.so"
  "opt:%{pkg_name_libcxx}-devel:%{_libdir}/libc++.modules.json"
  "opt:%{pkg_name_libcxx}-devel:%{_datadir}/libc++/v1/*"
  "opt:%{pkg_name_libcxx}-static:%{_libdir}/libc++.a"
  "opt:%{pkg_name_libcxx}-static:%{_libdir}/libc++experimental.a"
  "opt:%{pkg_name_libcxxabi}:%{_libdir}/libc++abi.so.*"
  "opt:%{pkg_name_libcxxabi}-static:%{_libdir}/libc++abi.a"
  "opt:%{pkg_name_llvm_libunwind}:%{_libdir}/libunwind.so.1"
  "opt:%{pkg_name_llvm_libunwind}:%{_libdir}/libunwind.so.1.0"
  "opt:%{pkg_name_llvm_libunwind}-devel:%{_includedir}/llvm-libunwind/__libunwind_config.h"
  "opt:%{pkg_name_llvm_libunwind}-devel:%{_includedir}/llvm-libunwind/libunwind.h"
  "opt:%{pkg_name_llvm_libunwind}-devel:%{_includedir}/llvm-libunwind/libunwind.modulemap"
  "opt:%{pkg_name_llvm_libunwind}-devel:%{_includedir}/llvm-libunwind/mach-o/compact_unwind_encoding.h"
  "opt:%{pkg_name_llvm_libunwind}-devel:%{_includedir}/llvm-libunwind/unwind.h"
  "opt:%{pkg_name_llvm_libunwind}-devel:%{_includedir}/llvm-libunwind/unwind_arm_ehabi.h"
  "opt:%{pkg_name_llvm_libunwind}-devel:%{_includedir}/llvm-libunwind/unwind_itanium.h"
  "opt:%{pkg_name_llvm_libunwind}-devel:%{_libdir}/llvm-unwind/libunwind.so"
  "opt:%{pkg_name_llvm_libunwind}-static:%{_libdir}/libunwind.a"
  "opt:%{pkg_name_bolt}:%{install_bindir}/llvm-bolt"
  "opt:%{pkg_name_bolt}:%{_bindir}/llvm-bolt-%{maj_ver}"
  "opt:%{pkg_name_bolt}:%{_bindir}/llvm-bolt"
  "opt:%{pkg_name_bolt}:%{install_bindir}/llvm-boltdiff"
  "opt:%{pkg_name_bolt}:%{_bindir}/llvm-boltdiff-%{maj_ver}"
  "opt:%{pkg_name_bolt}:%{_bindir}/llvm-boltdiff"
  "opt:%{pkg_name_bolt}:%{install_bindir}/llvm-bolt-binary-analysis"
  "opt:%{pkg_name_bolt}:%{_bindir}/llvm-bolt-binary-analysis-%{maj_ver}"
  "opt:%{pkg_name_bolt}:%{_bindir}/llvm-bolt-binary-analysis"
  "opt:%{pkg_name_bolt}:%{install_bindir}/llvm-bolt-heatmap"
  "opt:%{pkg_name_bolt}:%{_bindir}/llvm-bolt-heatmap-%{maj_ver}"
  "opt:%{pkg_name_bolt}:%{_bindir}/llvm-bolt-heatmap"
  "opt:%{pkg_name_bolt}:%{install_bindir}/merge-fdata"
  "opt:%{pkg_name_bolt}:%{_bindir}/merge-fdata-%{maj_ver}"
  "opt:%{pkg_name_bolt}:%{_bindir}/merge-fdata"
  "opt:%{pkg_name_bolt}:%{install_bindir}/perf2bolt"
  "opt:%{pkg_name_bolt}:%{_bindir}/perf2bolt-%{maj_ver}"
  "opt:%{pkg_name_bolt}:%{_bindir}/perf2bolt"
  "opt:%{pkg_name_bolt}:%{install_libdir}/libbolt_rt_hugify.a"
  "opt:%{pkg_name_bolt}:%{_libdir}/libbolt_rt_hugify.a"
  "opt:%{pkg_name_bolt}:%{install_libdir}/libbolt_rt_instr.a"
  "opt:%{pkg_name_bolt}:%{_libdir}/libbolt_rt_instr.a"
  "opt:%{pkg_name_polly}:%{install_libdir}/LLVMPolly.so"
  "opt:%{pkg_name_polly}:%{_libdir}/LLVMPolly.so"
  "opt:%{pkg_name_polly}:%{install_libdir}/libPolly.so.*"
  "opt:%{pkg_name_polly}:%{_libdir}/libPolly.so.*"
  "opt:%{pkg_name_polly}:%{install_libdir}/libPollyISL.so"
  "opt:%{pkg_name_polly}:%{_libdir}/libPollyISL.so"
  "opt:%{pkg_name_polly}:%{_mandir}/man1/polly-%{maj_ver}.1*"
  "opt:%{pkg_name_polly}:%{_mandir}/man1/polly.1*"
  "opt:%{pkg_name_polly}-devel:%{install_libdir}/libPolly.so"
  "opt:%{pkg_name_polly}-devel:%{_libdir}/libPolly.so"
  "opt:%{pkg_name_polly}-devel:%{install_includedir}/polly"
  "opt:%{pkg_name_polly}-devel:%{_includedir}/polly"
  "opt:%{pkg_name_polly}-devel:%{install_libdir}/cmake/polly"
  "opt:%{pkg_name_polly}-devel:%{_libdir}/cmake/polly"
)
%oreon_autosplit "${oreon_split_args[@]}"

%check
# TODO(kkleine): Instead of deleting test files we should mark them as expected
# to fail. See https://llvm.org/docs/CommandGuide/lit.html#cmdoption-lit-xfail

# Tell if the GTS version used by the newly built clang is equal to the
# expected version.
function is_gts_equal {
    local gts_used=$(`pwd`/%{_vpath_builddir}/bin/clang -v 2>&1 | grep "Selected GCC installation" | sed 's|.*/\([0-9]\+\)$|\1|')
    if [[ -z "%{gts_version}" ]]; then
      return 0
    fi
    test "x$gts_used" = "x%{gts_version}"
    return $?
}

# Increase open file limit while running tests.
if [[ $(ulimit -n) -lt 10000 ]]; then
  ulimit -n 10000
fi

%ifarch ppc64le
# TODO: Re-enable when ld.gold fixed its internal error.
rm llvm/test/tools/gold/PowerPC/mtriple.ll
%endif

# non reproducible errors
# TODO(kkleine): Add this to XFAIL instead?
rm llvm/test/tools/dsymutil/X86/swift-interface.test

cd llvm

%if %{with check}

#region Helper functions
# Call this function before setting up a next component to test.
function reset_test_opts()
{
    # See https://llvm.org/docs/CommandGuide/lit.html#general-options
    export LIT_OPTS="-vv --time-tests"
    export LIT_OPTS="$LIT_OPTS --timeout=600"

    # Set to mark tests as expected to fail.
    # See https://llvm.org/docs/CommandGuide/lit.html#cmdoption-lit-xfail
    unset LIT_XFAIL
    unset LIT_XFAIL_NOT

    # Set to mark tests to not even run.
    # See https://llvm.org/docs/CommandGuide/lit.html#cmdoption-lit-filter-out
    # Unfortunately LIT_FILTER_OUT is not accepting a list but a regular expression.
    # To make this easily maintainable, we'll create an associate array in bash,
    # to which you can append and later we'll join that array and escape dots (".")
    # in your test paths. The following line resets this array.
    # See also the function "test_list_to_regex".
    test_list_filter_out=()
    unset LIT_FILTER_OUT

    # Set for filtering out unit tests.
    # See http://google.github.io/googletest/advanced.html#running-a-subset-of-the-tests
    unset GTEST_FILTER

    # Some test (e.g. mlir) require this to be set.
    unset PYTHONPATH

    # We use them in some cases.
    unset LIT_NUM_SHARDS LIT_RUN_SHARD
}

# Convert array of test names into a regex.
# Call this function with an indexed array.
#
# Example:
#
#    testlist=()
#    testlist+=("foo")
#    testlist+=("bar")
#    export LIT_FILTER_OUT=$(test_list_to_regex testlist)
#
# Then $LIT_FILTER_OUT should evaluate to: (foo|bar)
function test_list_to_regex()
{
    local -n arr=$1
    # Prepare LIT_FILTER_OUT regex from index bash array
    # Join each element with a pipe symbol (regex for "or")
    arr=$(printf "|%s" "${arr[@]}")
    # Remove the initial pipe symbol
    arr=${arr:1}
    # Properly escape path dots (".") for use in regular expression
    arr=$(echo $arr | sed 's/\./\\./g')
    # Add enclosing parenthesis
    echo "($arr)"
}

# Similar to test_list_to_regex() except that this function exports
# the LIT_FILTER_OUT if there are tests in the given list.
# If there are no tests, the LIT_FILTER_OUT is unset in order to
# avoid issues with the llvm test system.
function adjust_lit_filter_out()
{
  local -n arr=$1
  local res=$(test_list_to_regex test_list_filter_out)
  if [[ "$res" != "()" ]]; then
    export LIT_FILTER_OUT=$res
  else
    unset LIT_FILTER_OUT
  fi
}
#endregion Helper functions

#region Test LLVM lit
# It's fine to always run this, even if we're not shipping python-lit.
reset_test_opts
%cmake_build --target check-lit
#endregion Test LLVM lit

#region Test libclc
%if %{with libclc}
reset_test_opts
%cmake_build --target check-libclc
%endif
#endregion Test libclc

#region Test LLVM
reset_test_opts
# Xfail testing of update utility tools
export LIT_XFAIL="tools/UpdateTestChecks"

# because ld.bfd incorrectly reports supported emulations there:

adjust_lit_filter_out test_list_filter_out

%cmake_build --target check-llvm
#endregion Test LLVM

#region Test CLANG
reset_test_opts
export LIT_XFAIL="$LIT_XFAIL;clang/test/CodeGen/profile-filter.c"

%cmake_build --target check-clang
#endregion Test Clang

#region Test Clang Tools
reset_test_opts
%ifarch %ix86
# Clang Tools :: clang-tidy/checkers/altera/struct-pack-align.cpp
export LIT_XFAIL="$LIT_XFAIL;clang-tidy/checkers/altera/struct-pack-align.cpp"
%endif
%cmake_build --target check-clang-tools
#endregion Test Clang Tools

#region Test OPENMP
reset_test_opts

#
# + /usr/bin/cmake --build redhat-linux-build -j6 --verbose --target check-openmp
# Change Dir: '/builddir/build/BUILD/openmp-17.0.6.src/redhat-linux-build'
# Run Build Command(s): /usr/bin/ninja-build -v -j 6 check-openmp
# [1/1] cd /builddir/build/BUILD/openmp-17.0.6.src/redhat-linux-build && /usr/bin/cmake -E echo check-openmp\ does\ nothing,\ dependencies\ not\ found.
#
# We're marking the tests that are failing with the follwing error as expected to fail (XFAIL):
#
#   gdb.error: No symbol "ompd_sizeof____kmp_gtid" in current context
#
# NOTE: It could be a different symbol in some tests.
export LIT_XFAIL="api_tests/test_ompd_get_curr_task_handle.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_get_enclosing_parallel_handle.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_get_generating_task_handle.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_get_icv_from_scope.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_get_scheduling_task_handle.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_get_state.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_get_task_frame.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_get_task_function.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_get_task_in_parallel.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_get_task_parallel_handle.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_get_thread_id.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_get_thread_in_parallel.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_parallel_handle_compare.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_rel_parallel_handle.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_rel_task_handle.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_rel_thread_handle.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_task_handle_compare.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_thread_handle_compare.c"
export LIT_XFAIL="$LIT_XFAIL;openmp_examples/ompd_icvs.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_get_curr_parallel_handle.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_get_display_control_vars.c"
export LIT_XFAIL="$LIT_XFAIL;api_tests/test_ompd_get_thread_handle.c"

%if %{with pgo}
unset LIT_XFAIL
%endif

# The following test is flaky and we'll filter it out
test_list_filter_out+=("libomp :: affinity/kmp-abs-hw-subset.c")
test_list_filter_out+=("libomp :: ompt/teams/distribute_dispatch.c")

# These tests fail more often than not, but not always.
test_list_filter_out+=("libomp :: worksharing/for/omp_collapse_many_GELTGT_int.c")
test_list_filter_out+=("libomp :: worksharing/for/omp_collapse_many_GTGEGT_int.c")
test_list_filter_out+=("libomp :: worksharing/for/omp_collapse_many_LTLEGE_int.c")
test_list_filter_out+=("libomp :: worksharing/for/omp_collapse_one_int.c")

%ifarch s390x
test_list_filter_out+=("libomp :: flush/omp_flush.c")
test_list_filter_out+=("libomp :: worksharing/for/omp_for_schedule_guided.c")
%endif

# The following tests seem pass on ppc64le and x86_64 and aarch64 only:
%ifnarch ppc64le x86_64 s390x aarch64
# Passes on ppc64le:
#   libomptarget :: powerpc64le-ibm-linux-gnu :: mapping/target_derefence_array_pointrs.cpp
#   libomptarget :: powerpc64le-ibm-linux-gnu-LTO :: mapping/target_derefence_array_pointrs.cpp
# Passes on x86_64:
#   libomptarget :: x86_64-pc-linux-gnu :: mapping/target_derefence_array_pointrs.cpp
#   libomptarget :: x86_64-pc-linux-gnu-LTO :: mapping/target_derefence_array_pointrs.cpp
# Passes on s390x:
#   libomptarget :: s390x-ibm-linux-gnu :: mapping/target_derefence_array_pointrs.cpp
#   libomptarget :: s390x-ibm-linux-gnu-LTO :: mapping/target_derefence_array_pointrs.cpp
export LIT_XFAIL="$LIT_XFAIL;mapping/target_derefence_array_pointrs.cpp"
%endif

%ifnarch x86_64
# Passes on x86_64:
#   libomptarget :: x86_64-pc-linux-gnu :: api/ompx_3d.c
#   libomptarget :: x86_64-pc-linux-gnu :: api/ompx_3d.cpp
#   libomptarget :: x86_64-pc-linux-gnu-LTO :: api/ompx_3d.c
#   libomptarget :: x86_64-pc-linux-gnu-LTO :: api/ompx_3d.cpp
# libomptarget :: aarch64-unknown-linux-gnu ::
export LIT_XFAIL="$LIT_XFAIL;api/ompx_3d.c"
export LIT_XFAIL="$LIT_XFAIL;api/ompx_3d.cpp"
%endif

%ifarch ppc64le
export LIT_XFAIL="$LIT_XFAIL;barrier/barrier.c"
export LIT_XFAIL="$LIT_XFAIL;critical/critical.c"
export LIT_XFAIL="$LIT_XFAIL;critical/lock-nested.c"
export LIT_XFAIL="$LIT_XFAIL;critical/lock.c"
export LIT_XFAIL="$LIT_XFAIL;parallel/parallel-firstprivate.c"
export LIT_XFAIL="$LIT_XFAIL;parallel/parallel-nosuppression.c"
export LIT_XFAIL="$LIT_XFAIL;parallel/parallel-simple.c"
export LIT_XFAIL="$LIT_XFAIL;parallel/parallel-simple2.c"
export LIT_XFAIL="$LIT_XFAIL;races/critical-unrelated.c"
export LIT_XFAIL="$LIT_XFAIL;races/lock-nested-unrelated.c"
export LIT_XFAIL="$LIT_XFAIL;races/lock-unrelated.c"
export LIT_XFAIL="$LIT_XFAIL;races/parallel-simple.c"
export LIT_XFAIL="$LIT_XFAIL;races/task-dependency.c"
export LIT_XFAIL="$LIT_XFAIL;races/task-taskgroup-unrelated.c"
export LIT_XFAIL="$LIT_XFAIL;races/task-two.c"
export LIT_XFAIL="$LIT_XFAIL;races/taskwait-depend.c"
export LIT_XFAIL="$LIT_XFAIL;races/task-taskwait-nested.c"
export LIT_XFAIL="$LIT_XFAIL;reduction/parallel-reduction-nowait.c"
export LIT_XFAIL="$LIT_XFAIL;reduction/parallel-reduction.c"
export LIT_XFAIL="$LIT_XFAIL;task/omp_task_depend_all.c"
export LIT_XFAIL="$LIT_XFAIL;task/task-barrier.c"
export LIT_XFAIL="$LIT_XFAIL;task/task-create.c"
export LIT_XFAIL="$LIT_XFAIL;task/task-dependency.c"
export LIT_XFAIL="$LIT_XFAIL;task/task-taskgroup-nested.c"
export LIT_XFAIL="$LIT_XFAIL;task/task-taskgroup.c"
export LIT_XFAIL="$LIT_XFAIL;task/task-taskwait-nested.c"
export LIT_XFAIL="$LIT_XFAIL;task/task-taskwait.c"
export LIT_XFAIL="$LIT_XFAIL;task/task_early_fulfill.c"
export LIT_XFAIL="$LIT_XFAIL;task/task_late_fulfill.c"
export LIT_XFAIL="$LIT_XFAIL;task/taskwait-depend.c"
export LIT_XFAIL="$LIT_XFAIL;worksharing/ordered.c"
export LIT_XFAIL="$LIT_XFAIL;api/omp_dynamic_shared_memory.c"
export LIT_XFAIL="$LIT_XFAIL;jit/empty_kernel_lvl1.c"
export LIT_XFAIL="$LIT_XFAIL;jit/empty_kernel_lvl2.c"
export LIT_XFAIL="$LIT_XFAIL;jit/type_punning.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/barrier_fence.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/bug49334.cpp"
export LIT_XFAIL="$LIT_XFAIL;offloading/default_thread_limit.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/ompx_bare.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/ompx_coords.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/ompx_saxpy_mixed.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/small_trip_count.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/small_trip_count_thread_limit.cpp"
export LIT_XFAIL="$LIT_XFAIL;offloading/spmdization.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/target_critical_region.cpp"
export LIT_XFAIL="$LIT_XFAIL;offloading/thread_limit.c"
export LIT_XFAIL="$LIT_XFAIL;api/omp_dynamic_shared_memory.c"
export LIT_XFAIL="$LIT_XFAIL;jit/empty_kernel_lvl1.c"
export LIT_XFAIL="$LIT_XFAIL;jit/empty_kernel_lvl2.c"
export LIT_XFAIL="$LIT_XFAIL;jit/type_punning.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/barrier_fence.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/bug49334.cpp"
export LIT_XFAIL="$LIT_XFAIL;offloading/default_thread_limit.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/ompx_bare.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/ompx_coords.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/ompx_saxpy_mixed.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/small_trip_count.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/small_trip_count_thread_limit.cpp"
export LIT_XFAIL="$LIT_XFAIL;offloading/spmdization.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/target_critical_region.cpp"
export LIT_XFAIL="$LIT_XFAIL;offloading/thread_limit.c"
export LIT_XFAIL="$LIT_XFAIL;mapping/auto_zero_copy.cpp"
export LIT_XFAIL="$LIT_XFAIL;mapping/auto_zero_copy_globals.cpp"
export LIT_XFAIL="$LIT_XFAIL;offloading/workshare_chunk.c"
export LIT_XFAIL="$LIT_XFAIL;ompt/target_memcpy.c"
export LIT_XFAIL="$LIT_XFAIL;ompt/target_memcpy_emi.c"
%endif

%ifarch s390x ppc64le
export LIT_XFAIL="$LIT_XFAIL;offloading/thread_state_1.c"
export LIT_XFAIL="$LIT_XFAIL;offloading/thread_state_2.c"
%endif

%ifarch riscv64
# The following tests are flaky and we'll filter them out.
test_list_filter_out+=("libomp :: affinity/kmp-affinity.c")
test_list_filter_out+=("libomp :: affinity/omp-places.c")
%endif

adjust_lit_filter_out test_list_filter_out

# This allows openmp tests to be re-run 4 times. Once they pass
# after being re-run, they are marked as FLAKYPASS.
# See https://github.com/llvm/llvm-project/pull/141851 for the
# --max-retries-per-test option.
# We don't know if 4 is the right number to use here we just
# need to start with some number.
# Once https://github.com/llvm/llvm-project/pull/142413 landed
# we can see the exact number of attempts the tests needed
# to pass. And then we can adapt this number.
export LIT_OPTS="$LIT_OPTS --max-retries-per-test=4"

%if %{with flang}
# Without this we run into a libflang_rt.runtime.so not found error.
# See https://github.com/llvm/llvm-project/pull/150722 for why this only
# happens when flang is found.
export LD_LIBRARY_PATH=%{buildroot}%{_libdir}${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}
%endif

%cmake_build --target check-openmp
#endregion Test OPENMP

%if %{with lldb}
# Don't run LLDB tests on s390x because more than 150 tests are failing there
%ifnarch s390x
## TODO(kkleine): Come back and re-enable testing for LLDB
## #region LLDB unit tests
## reset_test_opts
## %%cmake_build check-lldb-unit
## #endregion LLDB unit tests
##
## #region LLDB SB API tests
## reset_test_opts
## %%cmake_build check-lldb-api
## #endregion LLDB SB API tests
##
## #region LLDB shell tests
## reset_test_opts
## %%cmake_build check-lldb-shell
## #endregion LLDB shell tests
%endif
%endif

#region test libcxx
#endregion test libcxx


#region Test LLD
reset_test_opts
%cmake_build --target check-lld
#endregion Test LLD

#region Test MLIR
%if %{with mlir}
reset_test_opts

%ifarch s390x
# s390x does not support half-float
test_list_filter_out+=("MLIR :: python/ir/array_attributes.py")
test_list_filter_out+=("MLIR :: python/execution_engine.py")
%endif

%ifarch ppc64le
# Medium code model can result in relocation failures, see:
# https://github.com/llvm/llvm-project/issues/129499

# Additionally, support for converting to/from fp16 was added on
# Power9 processors (aka. Power ISA 3.0). Even if the above issue
# is fixed, avoid running execution_engine.py on servers that do
# not support this ISA level, using the following condition:
# if ! LD_SHOW_AUXV=1 /bin/true | grep -q arch_3_00; then
test_list_filter_out+=("MLIR :: python/execution_engine.py")
test_list_filter_out+=("MLIR :: python/multithreaded_tests.py")
test_list_filter_out+=("MLIR :: python/global_constructors.py")
%endif

%if %{with flang}
# TODO(kkleine): This test needs to be re-enabled. I currently only fails when building with flang.
# Here's the test failure: https://gist.github.com/kwk/5d551e27a28dfc1b34a09dca781f91df
test_list_filter_out+=("MLIR :: mlir-pdll-lsp-server/view-output.test")
%endif

adjust_lit_filter_out test_list_filter_out

export PYTHONPATH=%{buildroot}/%{python3_sitearch}
%cmake_build --target check-mlir
%endif
#endregion Test MLIR

#region BOLT tests
%if %{with build_bolt}
reset_test_opts

# Beginning with LLVM 20 this test has the "non-root-user" requirement
# and then the test should pass. But now it is flaky, hence we can only
# filter it out.
test_list_filter_out+=("BOLT :: unreadable-profile.test")

%ifarch aarch64
# Failing test cases on aarch64
# TODO(kkleine): The following used to fail on aarch64 but passed today.
#export LIT_XFAIL="$LIT_XFAIL;cache+-deprecated.test"
#export LIT_XFAIL="$LIT_XFAIL;bolt-icf.test"
#export LIT_XFAIL="$LIT_XFAIL;R_ABS.pic.lld.cpp"

# The following tests require LSE in order to run.
# More info at: https://github.com/llvm/llvm-project/issues/86485
if ! grep -q atomics /proc/cpuinfo; then
  test_list_filter_out+=("BOLT :: runtime/AArch64/basic-instrumentation.test")
  test_list_filter_out+=("BOLT :: runtime/AArch64/hook-fini.test")
  test_list_filter_out+=("BOLT :: runtime/AArch64/instrumentation-ind-call.c")
  test_list_filter_out+=("BOLT :: runtime/exceptions-instrumentation.test")
  test_list_filter_out+=("BOLT :: runtime/instrumentation-indirect-2.c")
  test_list_filter_out+=("BOLT :: runtime/pie-exceptions-split.test")
fi
%endif

adjust_lit_filter_out test_list_filter_out

%cmake_build --target check-bolt
%endif
#endregion BOLT tests

#region polly tests
%if %{with polly}
reset_test_opts
%cmake_build --target check-polly
%endif
#endregion polly tests

#region flang tests
%if %{with flang}
reset_test_opts

# https://github.com/llvm/llvm-project/issues/126051
test_list_filter_out+=("Flang :: Driver/linker-flags.f90")

# We filter our the location.f90 test for now because with LTO+PGO enabled,
# We miss the location.f90 entry in the loc_kind_array[ base, inclusion] entry.
# https://github.com/llvm/llvm-project/issues/156629
test_list_filter_out+=("Flang :: Lower/location.f90")

%ifarch riscv64
# The type Complex IEEE 128-bit floating point has not been implemented for
# RISC-V yet.
export LIT_XFAIL="$LIT_XFAIL;Integration/debug-complex-1.f90"
%endif

adjust_lit_filter_out test_list_filter_out

%cmake_build --target check-flang
%cmake_build --target check-flang-rt

%endif
#endregion flang tests

%endif

%if %{with snapshot_build}
# Do this here instead of in install so the check targets are also included.
cp %{_vpath_builddir}/.ninja_log %{buildroot}%{_datadir}
%endif

#endregion check

#region misc
%ldconfig_scriptlets -n %{pkg_name_llvm}-libs

%if %{without compat_build}
%ldconfig_scriptlets -n %{pkg_name_lld}-libs
%endif

%post -n %{pkg_name_llvm}-devel
update-alternatives --install %{_bindir}/llvm-config-%{maj_ver} llvm-config-%{maj_ver} %{install_bindir}/llvm-config %{__isa_bits}
%if %{without compat_build}
# Prioritize newer LLVM versions over older and 64-bit over 32-bit.
update-alternatives --install %{_bindir}/llvm-config llvm-config %{install_bindir}/llvm-config $((%{maj_ver}*100+%{__isa_bits}))

# Remove old llvm-config-%{__isa_bits} alternative. This will only do something during the
# first upgrade from a version that used it. In all other cases it will error, so suppress the
# expected error message.
update-alternatives --remove llvm-config %{_bindir}/llvm-config-%{__isa_bits} 2>/dev/null ||:

# During the upgrade from LLVM 16 (F38) to LLVM 17 (F39), we found out the
# main llvm-devel package was leaving entries in the alternatives system.
# Try to remove them now.
for v in 14 15 16; do
  if [[ -e %{_bindir}/llvm-config-$v
        && "x$(%{_bindir}/llvm-config-$v --version | awk -F . '{ print $1 }')" != "x$v" ]]; then
    update-alternatives --remove llvm-config-$v %{install_bindir}/llvm-config%{exec_suffix}-%{__isa_bits}
  fi
done
%endif

%postun -n %{pkg_name_llvm}-devel
if [ $1 -eq 0 ]; then
  update-alternatives --remove llvm-config%{exec_suffix} %{install_bindir}/llvm-config
fi
%if %{without compat_build}
# There are a number of different cases here:
# Uninstall: Remove alternatives.
# Patch version upgrade: Keep alternatives.
# Major version upgrade with installation of compat package: Keep alternatives for compat package.
# Major version upgrade without installation of compat package: Remove alternatives. However, we
# can't distinguish it from the previous case, so we conservatively leave it behind.
if [ $1 -eq 0 ]; then
  update-alternatives --remove llvm-config-%{maj_ver} %{install_bindir}/llvm-config
fi
%endif

%if %{without compat_build}
%post -n %{pkg_name_lld}
update-alternatives --install %{_bindir}/ld ld %{_bindir}/ld.lld 1

%postun -n %{pkg_name_lld}
if [ $1 -eq 0 ] ; then
  update-alternatives --remove ld %{_bindir}/ld.lld
fi
%endif
#endregion misc

#region files
%define expand_bins() %{lua:
  local bindir = rpm.expand("%{_bindir}")
  local install_bindir = rpm.expand("%{install_bindir}")
  local maj_ver = rpm.expand("%{maj_ver}")
  for arg in rpm.expand("%*"):gmatch("%S+") do
    print(install_bindir .. "/" .. arg .. "\\n")
    print(bindir .. "/" .. arg .. "-" .. maj_ver .. "\\n")
    if rpm.expand("%{without compat_build}") == "1" then
      print(bindir .. "/" .. arg .. "\\n")
    end
  end
}

%define expand_mans() %{lua:
  local mandir = rpm.expand("%{_mandir}")
  local maj_ver = rpm.expand("%{maj_ver}")
  for arg in rpm.expand("%*"):gmatch("%S+") do
    print(mandir .. "/man1/" .. arg .. "-" .. maj_ver .. ".1.gz\\n")
    if rpm.expand("%{without compat_build}") == "1" then
      print(mandir .. "/man1/" .. arg .. ".1.gz\\n")
    end
  end
}

%define expand_generic(d:i:) %{lua:
  local dir = rpm.expand("%{-d*}")
  local install_dir = rpm.expand("%{-i*}")
  for arg in rpm.expand("%*"):gmatch("%S+") do
    print(install_dir .. "/" .. arg .. "\\n")
    if rpm.expand("%{without compat_build}") == "1" then
      print(dir .. "/" .. arg .. "\\n")
    end
  end
}

%define expand_libs() %{expand_generic -d %{_libdir} -i %{install_libdir}  %*}
%define expand_libexecs() %{expand_generic -d %{_libexecdir} -i %{install_libexecdir} %*}
%define expand_includes() %{expand_generic -d %{_includedir} -i %{install_includedir} %*}
%define expand_datas() %{expand_generic -d %{_datadir} -i %{install_datadir} %*}

#region LLVM lit files
%if %{with python_lit}
%oreon_files -n python%{python3_pkgversion}-lit
%license llvm/utils/lit/LICENSE.TXT
%doc llvm/utils/lit/README.rst
%endif

%files -n %{pkg_name_llvm}-filesystem
%dir %{install_prefix}
%dir %{install_bindir}
%dir %{install_includedir}
%dir %{install_libdir}
%dir %{install_libdir}/cmake
%dir %{install_libexecdir}
%dir %{install_datadir}

%oreon_files -n %{pkg_name_llvm}
%license llvm/LICENSE.TXT
%if %{maj_ver} < 24
%else
%endif
%if %{maj_ver} >= 24
%endif

%oreon_files -n %{pkg_name_llvm}-libs
%license llvm/LICENSE.TXT
%if %{without compat_build}
%endif
%if %{with compat_build}
%endif
%if %{with bundle_compat_lib}
%endif

%oreon_files -n %{pkg_name_llvm}-devel
%license llvm/LICENSE.TXT
%ghost %{_bindir}/llvm-config-%{maj_ver}
%if %{without compat_build}
%ghost %{_bindir}/llvm-config
%endif

%oreon_files -n %{pkg_name_llvm}-doc
%license llvm/LICENSE.TXT

%oreon_files -n %{pkg_name_llvm}-static
%license llvm/LICENSE.TXT
%if %{without compat_build}
%endif

%oreon_files -n %{pkg_name_llvm}-cmake-utils
%license llvm/LICENSE.TXT

%oreon_files -n %{pkg_name_llvm}-test
%license llvm/LICENSE.TXT

%oreon_files -n %{pkg_name_llvm}-googletest
%license llvm/LICENSE.TXT
%if %{with snapshot_build}

%oreon_files -n %{pkg_name_llvm}-build-stats
%endif

%oreon_files -n %{pkg_name_clang}
%license clang/LICENSE.TXT
%if %{without compat_build}
%endif
%if %{maj_ver} >= 24
%endif
%if 0%{with pgo}
%endif

%oreon_files -n %{pkg_name_clang}-libs
%license clang/LICENSE.TXT
%if %{with bundle_compat_lib}
%endif
%ifarch x86_64
%endif

%oreon_files -n %{pkg_name_clang}-devel
%license clang/LICENSE.TXT
%dir %{install_datadir}/clang/
%if %{without compat_build}
%dir %{_datadir}/clang
%endif

%oreon_files -n %{pkg_name_clang}-resource-filesystem
%license clang/LICENSE.TXT
%dir %{_prefix}/lib/clang/
%dir %{_prefix}/lib/clang/%{maj_ver}/
%dir %{_prefix}/lib/clang/%{maj_ver}/bin/
%dir %{_prefix}/lib/clang/%{maj_ver}/include/
%dir %{_prefix}/lib/clang/%{maj_ver}/lib/
%dir %{_prefix}/lib/clang/%{maj_ver}/share/

%oreon_files -n %{pkg_name_clang}-analyzer
%license clang/LICENSE.TXT
%if %{without compat_build}
%endif

%oreon_files -n %{pkg_name_clang}-tools-extra
%license clang-tools-extra/LICENSE.TXT
%if %{maj_ver} >= 24
%endif
%if %{without compat_build}
%endif

%oreon_files -n %{pkg_name_clang}-tools-extra-devel
%license clang-tools-extra/LICENSE.TXT

%oreon_files -n git-clang-format%{pkg_suffix}
%license clang/LICENSE.TXT

%oreon_files -n python%{python3_pkgversion}-%{pkg_name_clang}
%license clang/LICENSE.TXT

%oreon_files -n %{pkg_name_compiler_rt}
%license compiler-rt/LICENSE.TXT
%ifarch x86_64 aarch64 riscv64
%endif
%ifnarch %{ix86} riscv64
%endif
%if "%{llvm_triple}" != "%{compiler_rt_triple}"
%endif

%oreon_files -n %{pkg_name_libomp}
%license openmp/LICENSE.TXT
%if %{with offload}
%if %{maj_ver} >= 24
%endif
%endif

%oreon_files -n %{pkg_name_libomp}-devel
%license openmp/LICENSE.TXT
%if %{with offload}
%if %{maj_ver} >= 24
%endif
%endif

%oreon_files -n %{pkg_name_lld}
%license lld/LICENSE.TXT
%ghost %{_bindir}/ld

%oreon_files -n %{pkg_name_lld}-devel
%license lld/LICENSE.TXT

%oreon_files -n %{pkg_name_lld}-libs
%license lld/LICENSE.TXT
%if %{with lldb}

%oreon_files -n %{pkg_name_lldb}
%license lldb/LICENSE.TXT
%if %{with bundle_compat_lib}
%endif

%oreon_files -n %{pkg_name_lldb}-devel
%if %{without compat_build}

%oreon_files -n python%{python3_pkgversion}-lldb
%endif
%endif
%if %{with mlir}

%oreon_files -n %{pkg_name_mlir}
%license LICENSE.TXT
%if "%{mlir_jit}" == "ON"
%endif

%oreon_files -n %{pkg_name_mlir}-static

%oreon_files -n %{pkg_name_mlir}-devel
%if "%{mlir_jit}" == "ON"
%endif
%if "%{mlir_jit}" == "ON"
%endif
%if %{with mlir_python}

%oreon_files -n python%{python3_pkgversion}-%{pkg_name_mlir}
%endif
%endif
%if %{with flang}

%oreon_files -n %{pkg_name_flang}
%license flang/LICENSE.TXT
%ifarch x86_64
%endif

%oreon_files -n %{pkg_name_flang}-runtime
%endif
%if %{with libclc}

%oreon_files -n %{pkg_name_libclc}
%license libclc/LICENSE.TXT
%doc libclc/README.md libclc/CREDITS.TXT

%oreon_files -n %{pkg_name_libclc}-spirv
%license libclc/LICENSE.TXT
%doc libclc/README.md libclc/CREDITS.TXT
%endif
%if %{with libcxx}

%oreon_files -n %{pkg_name_libcxx}
%license libcxx/LICENSE.TXT
%doc libcxx/CREDITS.TXT libcxx/TODO.TXT

%oreon_files -n %{pkg_name_libcxx}-devel

%oreon_files -n %{pkg_name_libcxx}-static
%license libcxx/LICENSE.TXT

%oreon_files -n %{pkg_name_libcxxabi}
%license libcxxabi/LICENSE.TXT
%doc libcxxabi/CREDITS.TXT

%oreon_files -n %{pkg_name_libcxxabi}-devel

%oreon_files -n %{pkg_name_libcxxabi}-static

%oreon_files -n %{pkg_name_llvm_libunwind}
%license libunwind/LICENSE.TXT

%oreon_files -n %{pkg_name_llvm_libunwind}-devel
%dir %{_libdir}/llvm-unwind

%oreon_files -n %{pkg_name_llvm_libunwind}-static
%endif
%if %{with build_bolt}

%oreon_files -n %{pkg_name_bolt}
%license bolt/LICENSE.TXT
%endif
%if %{with polly}

%oreon_files -n %{pkg_name_polly}
%license polly/LICENSE.TXT

%oreon_files -n %{pkg_name_polly}-devel
%endif


%changelog
%autochangelog
