# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash bd9da3e86f6b36d3ad38daf8571066324fb424e112bf24de137617b0688992cd
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global glslang_version a990be083b48bd2357fe0c2db553ca92ac125494

Name:           shaderc
Version:        2026.5
Release:        %{autorelease}
Summary:        Collection of tools, libraries, and tests for Vulkan shader compilation

License:        Apache-2.0
URL:            https://github.com/google/shaderc
Source0:        %{url}/archive/%{glslang_version}/shaderc-%{glslang_version}.tar.gz
Patch:          0001-Drop-third-party-code-in-CMakeLists.txt.patch
Patch:          glslang_linker_flags.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  sed
BuildRequires:  spirv-tools

BuildRequires:  glslang-devel
BuildRequires:  python3-devel
BuildRequires:  spirv-headers-devel
BuildRequires:  spirv-tools-devel

%description
A collection of tools, libraries and tests for shader compilation.

Shaderc aims to to provide:
 - a command line compiler with GCC- and Clang-like usage, for better
   integration with build systems
 - an API where functionality can be added without breaking existing clients
 - an API supporting standard concurrency patterns across multiple
   operating systems
 - increased functionality such as file #include support

%package    -n  glslc
Summary:        A command line compiler for GLSL/HLSL to SPIR-V

%description -n glslc
A command line compiler for GLSL/HLSL to SPIR-V.

%package    -n  libshaderc
Summary:        A library for compiling shader strings into SPIR-V

%description -n libshaderc
A library for compiling shader strings into SPIR-V.

%package -n     libshaderc-devel
Summary:        Development files for libshaderc
Requires:       libshaderc%{?_isa} = %{version}-%{release}

%description -n libshaderc-devel
A library for compiling shader strings into SPIR-V.

Development files for libshaderc.

%package -n     libshaderc-static
Summary:        A library for compiling shader strings into SPIR-V (static libraries)

%description -n libshaderc-static
A library for compiling shader strings into SPIR-V.

Static libraries for libshaderc.

%prep
%oreon_sha256
%autosetup -p1 -n %{name}-%{glslang_version}

rm -r third_party

sed -i -e '/build-version/d' glslc/CMakeLists.txt
echo \"shaderc $(grep -m1 -o '^v[[:digit:]]\{4\}\.[[:digit:]]\(-dev\)\? [[:digit:]]\{4\}-[[:digit:]]\{2\}-[[:digit:]]\{2\}$' CHANGES)\" \
        > glslc/src/build-version.inc
echo \"spirv-tools $(grep -m1 -o '^v[[:digit:]]\{4\}\.[[:digit:]]\(-dev\)\? [[:digit:]]\{4\}-[[:digit:]]\{2\}-[[:digit:]]\{2\}$' /usr/share/doc/spirv-tools/CHANGES)\" \
        >> glslc/src/build-version.inc
echo \"glslang %{glslang_version}\" >> glslc/src/build-version.inc

sed -i 's|SPIRV/GlslangToSpv.h|glslang/SPIRV/GlslangToSpv.h|' libshaderc_util/src/compiler.cc

%build
%cmake -DCMAKE_BUILD_TYPE=RelWithDebInfo \
       -DCMAKE_SKIP_RPATH=True \
       -DSHADERC_SKIP_TESTS=True \
       -DPYTHON_EXECUTABLE=%{python3} \
       -GNinja
%cmake_build

%install
%cmake_install
%oreon_autosplit \
  nodevel \
  opt:libshaderc:%{_libdir}/libshaderc_shared.so.1* \
  opt:libshaderc-devel:%{_includedir}/%{name} \
  opt:libshaderc-devel:%{_libdir}/libshaderc_shared.so \
  opt:libshaderc-devel:%{_libdir}/pkgconfig/shaderc.pc \
  opt:libshaderc-static:%{_libdir}/libshaderc.a \
  opt:libshaderc-static:%{_libdir}/libshaderc_combined.a \
  opt:libshaderc-static:%{_libdir}/pkgconfig/shaderc_static.pc \
  opt:libshaderc-static:%{_libdir}/pkgconfig/shaderc_combined.pc \
  opt:glslc:/*

%check
%ctest

%oreon_files -n glslc
%doc glslc/README.asciidoc
%license LICENSE

%oreon_files -n libshaderc
%doc AUTHORS CHANGES CONTRIBUTORS README.md
%license LICENSE

%oreon_files -n libshaderc-devel

%oreon_files -n libshaderc-static
%license LICENSE

%changelog
%autochangelog
