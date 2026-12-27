# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 25a42ef83b89f24686aea4f6ef83c245c507100a3733543512dad468209d819b
%global source1_hash 186b31463e836aa2cb39499cf722e8ec1d1b2429132fbb17b58656a5ef866fe4
%global source2_hash a59d47f3092bf0026a982b90a18d9b99c4a089c7651544d398a403947d198b9c
%global source3_hash d4e6977b8dfe8ca1213f6f8d039c27eee1092ad6fa7bd67d98a1a4935f3f45b5
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%undefine _preserve_static_debuginfo
%define _find_debuginfo_opts --no-ar-files

%global run_tests 1

%global bashcompletiondir %(pkg-config --variable=compatdir bash-completion)

%if "%{_lib}" == "lib"
  %global cpuarch 32
%else
  %global cpuarch 64
%endif

%bcond bootstrap 0

%if 0%{?bootstrap}
%global with_mysql 0
%global mysql --without-mysql
%global with_poppler 0
%global poppler --without-poppler
%global with_spatialite 0
%global spatialite --without-spatialite
%else
%global with_mysql 1
%global mysql --with-mysql
%global with_poppler 1
%global poppler --with-poppler
%global with_spatialite 1
%global spatialite "--with-spatialite"
%endif

%bcond_with mingw
%bcond_with python3
%bcond_with java

Name:          gdal
Version:       3.13.4
Release:       1%{?dist}
Summary:       GIS file format library
License:       MIT
URL:           http://www.gdal.org

Source0:       https://download.osgeo.org/gdal/%{version}/%{name}-%{version}%{?pre:%pre}.tar.xz
Source1:       http://download.osgeo.org/%{name}/%{version}/%{name}autotest-%{version}%{?pre:%pre}.zip
Source2:       cpl-config.h
Source3:       gdal-config


Patch0:        gdal_utils.patch
Patch1:        gdal_CMP0190.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: bison
BuildRequires: curl-devel
BuildRequires: expat-devel
BuildRequires: geos-devel
BuildRequires: json-c-devel
BuildRequires: libarchive-devel
BuildRequires: libpng-devel
BuildRequires: libpq-devel
BuildRequires: libtiff-devel
BuildRequires: libtirpc-devel
BuildRequires: mariadb-connector-c-devel
BuildRequires: openjpeg2-devel
BuildRequires: pcre2-devel
BuildRequires: proj-devel >= 5.2.0
BuildRequires: sqlite-devel
BuildRequires: swig
BuildRequires: unixODBC-devel
BuildRequires: unzip
BuildRequires: xz-devel
BuildRequires: zlib-devel

BuildRequires: libjpeg-turbo-devel
BuildRequires: openssl-devel

%if %{with_spatialite}
BuildRequires: libspatialite-devel
%endif
%if 0%{?with_poppler}
BuildRequires: poppler-devel
%endif

%if %{with python3}
BuildRequires: python3-devel
BuildRequires: python3-filelock
BuildRequires: python3-numpy
BuildRequires: python3-setuptools
BuildRequires: python3dist(pytest) >= 3.6
BuildRequires: python3dist(lxml) >= 4.5.1
%endif

%if %{with java}
BuildRequires: ant-openjdk25
BuildRequires: java-devel >= 1:1.6.0
BuildRequires: javapackages-local-openjdk25
BuildRequires: jpackage-utils
%endif

%if %{with mingw}
BuildRequires: mingw32-filesystem
BuildRequires: mingw32-gcc-c++
BuildRequires: mingw32-cfitsio
BuildRequires: mingw32-curl
BuildRequires: mingw32-dlfcn
BuildRequires: mingw32-expat
BuildRequires: mingw32-freexl
BuildRequires: mingw32-geos
BuildRequires: mingw32-giflib
BuildRequires: mingw32-json-c
BuildRequires: mingw32-libarchive
BuildRequires: mingw32-libgeotiff
BuildRequires: mingw32-libgta
BuildRequires: mingw32-libjpeg-turbo
BuildRequires: mingw32-libkml
BuildRequires: mingw32-liblerc
BuildRequires: mingw32-libpng
BuildRequires: mingw32-libspatialite
BuildRequires: mingw32-libtiff
BuildRequires: mingw32-libwebp
BuildRequires: mingw32-openexr
BuildRequires: mingw32-openjpeg2
BuildRequires: mingw32-pcre2
BuildRequires: mingw32-poppler
BuildRequires: mingw32-postgresql
BuildRequires: mingw32-proj
BuildRequires: mingw32-sqlite
BuildRequires: mingw32-xerces-c
BuildRequires: mingw32-xz-libs
BuildRequires: mingw32-zlib
BuildRequires: mingw32-zstd
%if %{with python3}
BuildRequires: mingw32-python3
BuildRequires: mingw32-python3-numpy
BuildRequires: mingw32-python3-setuptools
%endif

BuildRequires: mingw64-filesystem
BuildRequires: mingw64-gcc-c++
BuildRequires: mingw64-cfitsio
BuildRequires: mingw64-curl
BuildRequires: mingw64-dlfcn
BuildRequires: mingw64-expat
BuildRequires: mingw64-freexl
BuildRequires: mingw64-geos
BuildRequires: mingw64-giflib
BuildRequires: mingw64-json-c
BuildRequires: mingw64-libarchive
BuildRequires: mingw64-libgeotiff
BuildRequires: mingw64-libgta
BuildRequires: mingw64-libjpeg-turbo
BuildRequires: mingw64-libkml
BuildRequires: mingw64-liblerc
BuildRequires: mingw64-libpng
BuildRequires: mingw64-libspatialite
BuildRequires: mingw64-libtiff
BuildRequires: mingw64-libwebp
BuildRequires: mingw64-openexr
BuildRequires: mingw64-openjpeg2
BuildRequires: mingw64-pcre2
BuildRequires: mingw64-poppler
BuildRequires: mingw64-postgresql
BuildRequires: mingw64-proj
BuildRequires: mingw64-sqlite
BuildRequires: mingw64-xerces-c
BuildRequires: mingw64-xz-libs
BuildRequires: mingw64-zlib
BuildRequires: mingw64-zstd
%if %{with python3}
BuildRequires: mingw64-python3
BuildRequires: mingw64-python3-numpy
BuildRequires: mingw64-python3-setuptools
BuildRequires: ninja-build
%endif
%endif

Requires:      %{name}-libs%{?_isa} = %{version}-%{release}

%description
Geospatial Data Abstraction Library (GDAL/OGR) is a cross platform
C++ translator library for raster and vector geospatial data formats.
As a library, it presents a single abstract data model to the calling
application for all supported formats. It also comes with a variety of
useful commandline utilities for data translation and processing.

It provides the primary data access engine for many applications.
GDAL/OGR is the most widely used geospatial data access library.

%package devel
Summary:       Development files for the GDAL file format library
Requires:      %{name}-libs%{?_isa} = %{version}-%{release}

%description devel
This package contains development files for GDAL.

%package libs
Summary:       GDAL file format library
Provides:      bundled(g2lib) = 1.6.0
Provides:      bundled(degrib) = 2.14

%description libs
This package contains the GDAL file format library.

%if %{with java}
%package java
Summary:        Java modules for the GDAL file format library
Requires:       jpackage-utils
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description java
The GDAL Java modules provide support to handle multiple GIS file formats.

%package javadoc
Summary:        Javadocs for %{name}
Requires:       jpackage-utils
BuildArch:      noarch

%description javadoc
This package contains the API documentation for %{name}.
%endif

%if %{with python3}
%package -n python3-gdal
%{?python_provide:%python_provide python3-gdal}
Summary:        Python modules for the GDAL file format library
Requires:       python3-numpy
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n python3-gdal
The GDAL Python 3 modules provide support to handle multiple GIS file formats.

%package python-tools
Summary:        Python tools for the GDAL file format library
Requires:       python3-gdal

%description python-tools
The GDAL Python package provides number of tools for programming and
manipulating GDAL file format library

%global __provides_exclude_from ^%{python3_sitearch}/.*\.so$
%endif

%if %{with mingw}
%package -n mingw32-%{name}
Summary:       MinGW Windows GDAL library
Provides:      bundled(g2lib) = 1.6.0
Provides:      bundled(degrib) = 2.14
BuildArch:     noarch

%description -n mingw32-%{name}
MinGW Windows GDAL library.

%package -n mingw32-%{name}-tools
Summary:       MinGW Windows GDAL library tools
BuildArch:     noarch

%description -n mingw32-%{name}-tools
MinGW Windows GDAL library tools.

%if %{with python3}
%package -n mingw32-python3-%{name}
Summary:       MinGW Windows Python3 GDAL bindings

%description -n mingw32-python3-%{name}
MinGW Windows Python3 GDAL bindings.
%endif

%package -n mingw64-%{name}
Summary:       MinGW Windows GDAL library
Provides:      bundled(g2lib) = 1.6.0
Provides:      bundled(degrib) = 2.14
BuildArch:     noarch

%description -n mingw64-%{name}
MinGW Windows GDAL library.

%package -n mingw64-%{name}-tools
Summary:       MinGW Windows GDAL library tools
BuildArch:     noarch

%description -n mingw64-%{name}-tools
MinGW Windows GDAL library tools.

%if %{with python3}
%package -n mingw64-python3-%{name}
Summary:       MinGW Windows Python3 GDAL bindings

%description -n mingw64-python3-%{name}
MinGW Windows Python3 GDAL bindings.
%endif

%{?mingw_debug_package}
%endif

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
echo '%{source2_hash}  %{SOURCE2}' | sha256sum -c -
echo '%{source3_hash}  %{SOURCE3}' | sha256sum -c -
%autosetup -N -p1 -n %{name}-%{version}%{?pre:%pre}

rm -rf frmts/png/libpng
rm -rf frmts/gif/giflib
rm -rf frmts/jpeg/libjpeg
rm -rf frmts/jpeg/libjpeg12
rm -rf frmts/gtiff/libgeotiff
rm -rf mrf/LERCV1
rm -rf third_party/LercLib

unzip %{SOURCE1}
mv %{name}autotest-%{version}%{?pre:%pre} autotest

%autopatch -p1


%build
%cmake \
  -DCMAKE_BUILD_TYPE=RelWithDebInfo \
  -DCMAKE_INSTALL_INCLUDEDIR=include/gdal \
  -DGDAL_USE_EXTERNAL_LIB=ON \
  -DGDAL_USE_INTERNAL_LIBS=OFF \
%if %{with java}
  -DGDAL_JAVA_INSTALL_DIR=%{_jnidir}/%{name} \
  -DGDAL_JAVA_JNI_INSTALL_DIR=%{_jnidir}/%{name} \
%endif
  -DGDAL_BUILD_OPTIONAL_DRIVERS=OFF \
  -DOGR_BUILD_OPTIONAL_DRIVERS=OFF \
  -DBUILD_PYTHON_BINDINGS=OFF \
  -DBUILD_TESTING=OFF
%cmake_build

%if %{with mingw}
%mingw_cmake \
  -DCMAKE_BUILD_TYPE=RelWithDebInfo \
  -DBUILD_TESTING=OFF \
  -DCMAKE_INSTALL_INCLUDEDIR=include/gdal \
  -DGDAL_USE_EXTERNAL_LIB=ON \
  -DGDAL_USE_INTERNAL_LIBS=OFF
%mingw_make_build
%endif

%install
%cmake_install

%if %{with mingw}
%mingw_make_install
rm -r %{buildroot}%{mingw32_datadir}
rm -r %{buildroot}%{mingw64_datadir}
%endif

mv %{buildroot}%{_includedir}/%{name}/cpl_config.h %{buildroot}%{_includedir}/%{name}/cpl_config-%{cpuarch}.h
cp -a %{SOURCE2} %{buildroot}%{_includedir}/%{name}/cpl_config.h
mv %{buildroot}%{_bindir}/%{name}-config %{buildroot}%{_bindir}/%{name}-config-%{cpuarch}
cp -a %{SOURCE3} %{buildroot}%{_bindir}/%{name}-config

find %{buildroot} -name '*.py' -exec sed -i 's|^#!python$|#!/usr/bin/python3|g' {} \;

%if %{without python3}
for p in gdal2tiles gdal2xyz gdal_calc gdal_edit gdal_fillnodata gdal_merge gdal_pansharpen \
         gdal_polygonize gdal_proximity gdal_retile gdal_sieve gdalchksum gdalcompare \
         gdalident gdalimport gdalmove ogr_layer_algebra ogrmerge pct2rgb rgb2pct ; do
    rm -f %{buildroot}%{_datadir}/bash-completion/completions/${p}{,.py}
    rm -f %{buildroot}%{_mandir}/man1/${p}.1*
done
%endif

%if %{with mingw}
%mingw_debug_install_post
%endif

gdal_py_splits=""
for t in gdal2tiles gdal2xyz gdalattachpct gdal_calc gdalcompare gdal_edit gdal_fillnodata gdal_merge gdalmove gdal_pansharpen gdal_polygonize gdal_proximity gdal_retile gdal_sieve ogr_layer_algebra ogrmerge pct2rgb rgb2pct; do
  gdal_py_splits="$gdal_py_splits opt:python-tools:%{_bindir}/${t} opt:python-tools:%{_bindir}/${t}.py opt:python-tools:%{_datadir}/bash-completion/completions/${t} opt:python-tools:%{_datadir}/bash-completion/completions/${t}.py opt:python-tools:%{_mandir}/man1/${t}.1*"
done
%oreon_autosplit \
  opt:mingw32-python3-%{name}:%{mingw32_libdir}/python* \
  opt:mingw32-python3-%{name}:%{mingw32_bindir}/*.py \
  opt:mingw32-%{name}-tools:%{mingw32_bindir}/*.exe \
  opt:mingw32-%{name}:%{mingw32_prefix} \
  opt:mingw64-python3-%{name}:%{mingw64_libdir}/python* \
  opt:mingw64-python3-%{name}:%{mingw64_bindir}/*.py \
  opt:mingw64-%{name}-tools:%{mingw64_bindir}/*.exe \
  opt:mingw64-%{name}:%{mingw64_prefix} \
  opt:javadoc:%{_jnidir}/%{name}/gdal-*-javadoc.jar \
  opt:java:%{_jnidir}/%{name} \
  opt:python3-gdal:%{python3_sitearch} \
  $gdal_py_splits \
  devel:%{_bindir}/%{name}-config* \
  devel:%{_datadir}/bash-completion/completions/gdal-config \
  devel:%{_mandir}/man1/gdal-config.* \
  libs:%{_libdir}/libgdal.so.* \
  libs:%{_datadir}/%{name} \
  libs:%{_libdir}/gdalplugins

%if 0%{run_tests}

%check
%ifnarch s390x ppc64le
%ctest || :
%endif
%endif

%oreon_files

%oreon_files libs
%license LICENSE.TXT
%doc NEWS.md PROVENANCE.TXT COMMITTERS

%oreon_files devel

%if %{with java}
%oreon_files java

%oreon_files javadoc
%endif

%if %{with python3}
%oreon_files -n python3-gdal
%doc swig/python/README.rst

%oreon_files python-tools
%endif

%if %{with mingw}
%oreon_files -n mingw32-%{name}
%license LICENSE.TXT

%oreon_files -n mingw32-%{name}-tools

%oreon_files -n mingw32-python3-%{name}

%oreon_files -n mingw64-%{name}
%license LICENSE.TXT

%oreon_files -n mingw64-%{name}-tools

%oreon_files -n mingw64-python3-%{name}
%endif


%changelog
%autochangelog
