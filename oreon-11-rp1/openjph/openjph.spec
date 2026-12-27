# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3437f296ff8531b35558650b0ed7fde45cad39394329eef4064a3d4900cf101f
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global real_name OpenJPH
%bcond mingw 0

Name:           openjph
Version:        0.33.0
Release:        %{autorelease}
Summary:        Open-source implementation of JPEG2000 Part-15 (or JPH or HTJ2K)
License:        BSD-2-Clause
URL:            https://openjph.org/
Source0:        https://github.com/aous72/%{real_name}/archive/refs/tags/%{version}/%{real_name}-%{version}.tar.gz


BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires:  cmake
BuildRequires:  pkgconfig(libtiff-4)

%if %{with mingw}
BuildRequires:  mingw32-filesystem
BuildRequires:  mingw32-gcc-c++
BuildRequires:  mingw32-libtiff

BuildRequires:  mingw64-filesystem
BuildRequires:  mingw64-gcc-c++
BuildRequires:  mingw64-libtiff
%endif

%description
Open source implementation of High-throughput JPEG2000 (HTJ2K), also known as
JPH, JPEG2000 Part 15, ISO/IEC 15444-15, and ITU-T T.814. Here, we are
interested in implementing the HTJ2K only, supporting features that are defined
in JPEG2000 Part 1. For example, for wavelet transform, only reversible 5/3 and
irreversible 9/7 are supported.

%package -n lib%{name}
Summary:        JPEG-2000 Part-15 library

%description -n lib%{name}
This package contains libopenjph, a library implementing the JPEG-2000
standard Part 15.

%package -n lib%{name}-devel
Summary:        Development files for libopenjph, a JPEG-2000 library
Requires:       pkgconfig(libjpeg)
Requires:       lib%{name}%{?_isa} = %{version}-%{release}

%description -n lib%{name}-devel
This package contains libopenjph, a library implementing the JPEG-2000
standard Part 15.

%if %{with mingw}
%package -n mingw32-lib%{name}
Summary:       MinGW Windows %{name} library
BuildArch:     noarch

%description -n mingw32-lib%{name}
%{summary}.

%package -n mingw32-%{name}
Summary:       MinGW Windows %{name} tools
Requires:      mingw32-lib%{name} = %{version}-%{release}
BuildArch:     noarch

%description -n mingw32-%{name}
%{summary}.

%package -n mingw64-lib%{name}
Summary:       MinGW Windows %{name} library
BuildArch:     noarch

%description -n mingw64-lib%{name}
%{summary}.

%package -n mingw64-%{name}
Summary:       MinGW Windows %{name} tools
Requires:      mingw64-lib%{name} = %{version}-%{release}
BuildArch:     noarch

%description -n mingw64-%{name}
%{summary}.

%{?mingw_debug_package}
%endif

%prep
%oreon_sha256
%autosetup -n %{real_name}-%{version} -p1

%build
%cmake -DCMAKE_INSTALL_LIBDIR=%{_lib}
%cmake_build

%if %{with mingw}
%mingw_cmake -DCMAKE_DLL_NAME_WITH_SOVERSION=ON
%mingw_make_build
%endif

%install
%cmake_install
%if %{with mingw}
%mingw_make_install

%mingw_debug_install_post
%endif
%oreon_autosplit \
  nodevel \
  opt:mingw32-%{name}:%{mingw32_bindir}/*.exe \
  opt:mingw32-lib%{name}:%{mingw32_prefix} \
  opt:mingw64-%{name}:%{mingw64_bindir}/*.exe \
  opt:mingw64-lib%{name}:%{mingw64_prefix} \
  lib%{name}:%{_libdir}/lib%{name}.so.* \
  lib%{name}-devel:%{_includedir} \
  lib%{name}-devel:%{_libdir}/cmake \
  lib%{name}-devel:%{_libdir}/pkgconfig \
  lib%{name}-devel:%{_libdir}/lib%{name}.so

%oreon_files
%doc README.md

%oreon_files -n lib%{name}
%license LICENSE

%oreon_files -n lib%{name}-devel

%if %{with mingw}
%oreon_files -n mingw32-lib%{name}
%license LICENSE

%oreon_files -n mingw32-%{name}

%oreon_files -n mingw64-lib%{name}
%license LICENSE

%oreon_files -n mingw64-%{name}
%endif


%changelog
%autochangelog
