# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 0344a7f4dee60cb59aa3898537db71e704657e7ed5d1ab3d4abf21f15c8a6cdd
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with mingw

Name:          tesseract
Version:       5.5.6
Release:       1%{?dist}
Summary:       Raw OCR Engine

License:       Apache-2.0
URL:           https://github.com/tesseract-ocr/%{name}
Source0:       https://github.com/tesseract-ocr/tesseract/archive/%{version}%{?pre:-%pre}/%{name}-%{version}%{?pre:-%pre}.tar.gz

Patch1:        tesseract_cmake.patch

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: libcurl-devel
BuildRequires: giflib-devel
BuildRequires: leptonica-devel
BuildRequires: libicu-devel
BuildRequires: libjpeg-turbo-devel
BuildRequires: libtool
BuildRequires: libtiff-devel
BuildRequires: libwebp-devel
BuildRequires: pango-devel
BuildRequires: /usr/bin/asciidoc
BuildRequires: /usr/bin/xsltproc

%if %{with mingw}
BuildRequires: mingw32-curl
BuildRequires: mingw32-filesystem
BuildRequires: mingw32-gcc-c++
BuildRequires: mingw32-giflib
BuildRequires: mingw32-binutils
BuildRequires: mingw32-icu
BuildRequires: mingw32-leptonica
BuildRequires: mingw32-libgomp
BuildRequires: mingw32-libjpeg-turbo
BuildRequires: mingw32-libtiff
BuildRequires: mingw32-libwebp
BuildRequires: mingw32-pango

BuildRequires: mingw64-curl
BuildRequires: mingw64-filesystem
BuildRequires: mingw64-gcc-c++
BuildRequires: mingw64-giflib
BuildRequires: mingw64-binutils
BuildRequires: mingw64-icu
BuildRequires: mingw64-leptonica
BuildRequires: mingw64-libgomp
BuildRequires: mingw64-libjpeg-turbo
BuildRequires: mingw64-libtiff
BuildRequires: mingw64-libwebp
BuildRequires: mingw64-pango
BuildRequires: ninja-build
%endif

Requires:      %{name}-libs%{?_isa} = %{version}-%{release}

%global _description %{expand:
A commercial quality OCR engine originally developed at HP between 1985 and
1995. In 1995, this engine was among the top 3 evaluated by UNLV. It was
open-sourced by HP and UNLV in 2005.}

%description %_description

%package devel
Summary:       Development files for %{name}
Requires:      %{name}-libs%{?_isa} = %{version}-%{release}
Provides:      pkgconfig(tesseract) = %{version}

%description devel %_description

The %{name}-devel package contains header file for
developing applications that use %{name}.

%package libs
Summary:       Shared libraries for %{name}
Conflicts:     %{name} < 5.4.1-4
Requires:      %{name}-common = %{version}-%{release}

%description libs %_description

The %{name}-libs package contains shared libraries
for %{name}.

%package common
Summary:       Configuration files for ${name}
Conflicts:     %{name} < 5.5.0-5
Requires:      tesseract-langpack-eng
BuildArch:     noarch

%description common %_description

The %{name}-common package contains configuration files for %{name}.

%package tools
Summary:       Training tools for %{name}
Requires:      %{name}%{?_isa} = %{version}-%{release}

%description tools %_description

The %{name}-tools package contains tools for training %{name}.

%package -n mingw32-%{name}
Summary:       MinGW Windows tesseract-ocr library
BuildArch:     noarch

%description -n mingw32-%{name}
MinGW Windows tesseract-ocr library.

%package -n mingw32-%{name}-tools
Summary:       MinGW Windows tesseract-ocr library tools
Requires:      mingw32-%{name} = %{version}-%{release}
BuildArch:     noarch

%description -n mingw32-%{name}-tools
MinGW Windows tesseract-ocr library tools.

%package -n mingw64-%{name}
Summary:       MinGW Windows tesseract-ocr library
BuildArch:     noarch

%description -n mingw64-%{name}
MinGW Windows tesseract-ocr library.

%package -n mingw64-%{name}-tools
Summary:       MinGW Windows tesseract-ocr library tools
Requires:      mingw64-%{name} = %{version}-%{release}
BuildArch:     noarch

%description -n mingw64-%{name}-tools
MinGW Windows tesseract-ocr library tools.

%{?mingw_debug_package}

%prep
%oreon_sha256
%autosetup -p1 -n %{name}-%{version}%{?pre:-%pre}

%build
%cmake -DCMAKE_INSTALL_LIBDIR=%{_lib} -DTESSDATA_PREFIX=%{_datadir}/%{name}
%cmake_build

man_xslt=http://docbook.sourceforge.net/release/xsl/current/manpages/docbook.xsl
for file in doc/*.asc; do
    asciidoc -b docbook -d manpage -o - $file | XML_CATALOG_FILES=%{_sysconfdir}/xml/catalog xsltproc --nonet -o ${file/.asc/} $man_xslt -
done

%if %{with mingw}
MINGW32_CMAKE_ARGS=-DTESSDATA_PREFIX=%{mingw32_datadir}/%{name} \
MINGW64_CMAKE_ARGS=-DTESSDATA_PREFIX=%{mingw64_datadir}/%{name}
%mingw_cmake -DSW_BUILD=OFF -DLEPT_TIFF_RESULT=1
%mingw_make_build
%endif

%install
%cmake_install
mkdir -p %{buildroot}%{_mandir}/{man1,man5}/
cp -a doc/*.1 %{buildroot}%{_mandir}/man1/
cp -a doc/*.5 %{buildroot}%{_mandir}/man5/

%if %{with mingw}
%mingw_make_install
%mingw_debug_install_post
%endif
%oreon_autosplit \
  opt:mingw32-%{name}-tools:%{mingw32_bindir}/*.exe \
  opt:mingw32-%{name}:%{mingw32_prefix} \
  opt:mingw64-%{name}-tools:%{mingw64_bindir}/*.exe \
  opt:mingw64-%{name}:%{mingw64_prefix} \
  main:%{_bindir}/%{name} \
  main:%{_mandir}/man1/tesseract.1* \
  tools:%{_bindir} \
  tools:%{_mandir} \
  libs:%{_libdir}/lib%{name}.so.* \
  common:%{_datadir}/%{name}

%oreon_files
%license LICENSE
%doc AUTHORS ChangeLog README.md

%oreon_files devel

%oreon_files libs

%oreon_files common
%license LICENSE

%oreon_files tools

%if %{with mingw}
%oreon_files -n mingw32-%{name}
%license LICENSE

%oreon_files -n mingw32-%{name}-tools

%oreon_files -n mingw64-%{name}
%license LICENSE

%oreon_files -n mingw64-%{name}-tools
%endif


%changelog
%autochangelog
