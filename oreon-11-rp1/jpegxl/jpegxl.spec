# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 24d18c9af2d1f5a17730b3f8d3f70a5c16e5ac303f5d9d5fe9dc00cf7ca82af2
%global source1_hash a1c98d6f3d4810ccb7e33fd5b1dc94f2d000799e81516550436168b990da0071
%global source2_hash 5f3da7e69791e383d087685ff628c4f2b995e496da2fcefe4b0ec7336656393a
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%undefine __cmake_in_source_build

%global toolchain clang

%global sover_old 0.10

%bcond_with gimp_plugin
%bcond_without tcmalloc

%global common_description %{expand:
This package contains a reference implementation of JPEG XL (encoder and
decoder).}

Name:           jpegxl
Epoch:          1
Version:        0.13.0
Release:        %{autorelease}
Summary:        JPEG XL image format reference implementation

License:        BSD-3-Clause AND Apache-2.0 AND Zlib
URL:            https://jpeg.org/jpegxl/
Source0:        https://github.com/libjxl/libjxl/archive/v%{version}/libjxl-%{version}.tar.gz

Source1:        https://tarballs.oreonhq.com/third_party-%{version}.tar.gz
Source2:        https://tarballs.oreonhq.com/testdata-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires:  asciidoc
BuildRequires:  cmake
BuildRequires:  doxygen
BuildRequires:  graphviz
BuildRequires:  graphviz-gd
BuildRequires:  giflib-devel
%if %{with tcmalloc}
BuildRequires:  gperftools-devel
%endif
BuildRequires:  ninja-build
%if %{with gimp_plugin}
BuildRequires:  pkgconfig(gimp-3.0)
%endif
BuildRequires:  gtest-devel
BuildRequires:  gflags-devel
BuildRequires:  gmock-devel
BuildRequires:  pkgconfig(libhwy)
BuildRequires:  pkgconfig(libbrotlicommon)
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(OpenEXR)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  python3-devel
%if 0%{?new_soname}
BuildRequires:  libjxl < %{epoch}:%{version}
%endif

Provides:       bundled(sjpeg) = 0-0.1.20250403git94e0df6
Provides:       bundled(skcms) = 0-0.1.20250916git96d9171

%description
%common_description

%package     -n libjxl-utils
Summary:        Utilities for manipulating JPEG XL images
Recommends:     gimp-jxl-plugin   = %{epoch}:%{version}-%{release}
Provides:       jpegxl-utils = %{epoch}:%{version}-%{release}
Obsoletes:      jpegxl-utils < 0.3.7-5

%description -n libjxl-utils
%{common_description}

%package     -n libjxl-devtools
Summary:        Development tools for JPEG-XL
Requires:       libjxl%{?_isa} = %{epoch}:%{version}-%{release}

%description -n libjxl-devtools
%{common_description}

Development tools for JPEG-XL

%package        doc
Summary:        Documentation for JPEG-XL
BuildArch:      noarch

%description    doc
%{common_description}

Documentation for JPEG-XL.

%package     -n libjxl
Summary:        Library files for JPEG-XL
Requires:       shared-mime-info
Provides:       jpegxl-libs = %{epoch}:%{version}-%{release}
Obsoletes:      jpegxl-libs < 0.3.7-5
Obsoletes:      jxl-pixbuf-loader < %{epoch}:%{version}-%{release}
%if %{without gimp_plugin}
Obsoletes:      gimp-jxl-plugin < 1:0.10.3-4
%endif

%description -n libjxl
%{common_description}

Library files for JPEG-XL.

%package     -n libjxl-devel
Summary:        Development files for JPEG-XL
Requires:       libjxl%{?_isa} = %{epoch}:%{version}-%{release}
Provides:       jpegxl-devel = %{epoch}:%{version}-%{release}
Obsoletes:      jpegxl-devel < 0.3.7-5

%description -n libjxl-devel
%{common_description}

Development files for JPEG-XL.

%if %{with gimp_plugin}
%package     -n gimp-jxl-plugin
Summary:        A plugin for loading and saving JPEG-XL images
Requires:       gimp

%description -n gimp-jxl-plugin
This is a GIMP plugin for loading and saving JPEG-XL images.
%endif

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
echo '%{source2_hash}  %{SOURCE2}' | sha256sum -c -
%autosetup -p1 -n libjxl-%{version}
rm -rf testdata/ third_party/
%setup -q -T -D -a 1 -a 2 -n libjxl-%{version}

%build
export CC=clang CXX=clang++
%cmake  -DENABLE_CCACHE=1 \
        -DBUILD_TESTING=ON \
        -DINSTALL_GTEST:BOOL=OFF \
        -DJPEGXL_ENABLE_BENCHMARK:BOOL=OFF \
        -DJPEGXL_ENABLE_PLUGINS:BOOL=ON \
        -DJPEGXL_ENABLE_PLUGIN_GDKPIXBUF:BOOL=OFF \
        -DJPEGXL_FORCE_SYSTEM_BROTLI:BOOL=ON \
        -DJPEGXL_FORCE_SYSTEM_GTEST:BOOL=ON \
        -DJPEGXL_FORCE_SYSTEM_HWY:BOOL=ON \
        -DJPEGXL_WARNINGS_AS_ERRORS:BOOL=OFF \
        -DBUILD_SHARED_LIBS:BOOL=ON \
        -DBUNDLE_LIBPNG_DEFAULT:BOOL=OFF \
        -DBUNDLE_GFLAGS_DEFAULT:BOOL=OFF \
        -DJPEGXL_ENABLE_DEVTOOLS=ON
%cmake_build -- all doc

%install
%cmake_install

%if 0%{?new_soname}
cp -p %{_libdir}/libjxl.so.%{sover_old}*     \
  %{_libdir}/libjxl_threads.so.%{sover_old}* \
  %{_libdir}/libjxl_cms.so.%{sover_old}* \
  %{buildroot}%{_libdir}
%endif
%oreon_autosplit \
  nodevel \
  opt:gimp-jxl-plugin:%{_libdir}/gimp \
  libjxl-utils:%{_bindir}/cjxl \
  libjxl-utils:%{_bindir}/djxl \
  libjxl-utils:%{_bindir}/jxlinfo \
  libjxl-utils:%{_mandir}/man1/cjxl.* \
  libjxl-utils:%{_mandir}/man1/djxl.* \
  libjxl-devtools:%{_bindir} \
  libjxl-devel:%{_includedir} \
  libjxl-devel:%{_libdir}/pkgconfig \
  libjxl-devel:%{_libdir}/*.so \
  libjxl-devel:%{_libdir}/*.a \
  libjxl:%{_libdir}/libjxl*.so.* \
  libjxl:%{_datadir}/mime

%check
%ifnarch s390x
%ctest
%endif

%oreon_files -n libjxl-utils
%doc CONTRIBUTING.md CONTRIBUTORS README.md

%oreon_files -n libjxl-devtools

%files doc
%doc doc/*.md
%doc %{_vpath_builddir}/doc/html
%license LICENSE

%oreon_files -n libjxl
%license LICENSE

%oreon_files -n libjxl-devel
%doc CONTRIBUTING.md

%if %{with gimp_plugin}
%oreon_files -n gimp-jxl-plugin
%license LICENSE
%endif


%changelog
%autochangelog
