# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b736c311057f2b426eb465d4e7867da4eb4e76d69be27f45bfa359189f97c0b0

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global mingw_build_ucrt64 1
%{?mingw_package_header}

# static archives only, no debuginfo
%global debug_package %{nil}
%global __strip /bin/true

# mesa has no lto so the archives cant either
%define _lto_cflags %{nil}

Name:           DirectX-Headers
Version:        1.721.2
Release:        1%{?dist}
Summary:        Official Direct3D 12 headers

License:        MIT
URL:            https://github.com/microsoft/DirectX-Headers
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
Patch0:         DirectX-Headers-mingw-d3d12.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  meson
BuildRequires:  gcc-c++
# tests only run under wsl
%{?_with_test:BuildRequires: gtest-devel}

BuildRequires: mingw32-filesystem
BuildRequires: mingw32-gcc-c++
BuildRequires: mingw32-crt
BuildRequires: mingw32-headers
BuildRequires: mingw32-libgcc
BuildRequires: mingw32-libstdc++
BuildRequires: mingw32-winpthreads

BuildRequires: mingw64-filesystem
BuildRequires: mingw64-gcc-c++
BuildRequires: mingw64-crt
BuildRequires: mingw64-headers
BuildRequires: mingw64-libgcc
BuildRequires: mingw64-libstdc++
BuildRequires: mingw64-winpthreads

BuildRequires: ucrt64-filesystem
BuildRequires: ucrt64-gcc-c++
BuildRequires: ucrt64-crt
BuildRequires: ucrt64-headers
BuildRequires: ucrt64-libgcc
BuildRequires: ucrt64-libstdc++
BuildRequires: ucrt64-winpthreads


%description
Official Direct3D 12 headers

%package        devel
Summary:        Development files for %{name}
Provides:       %{name}-static = %{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.


%package -n mingw32-directx-headers
Summary:        Official DirectX headers available under an open source license

%description -n mingw32-directx-headers
Official DirectX headers available under an open source license

%package -n mingw64-directx-headers
Summary:        Official DirectX headers available under an open source license

%description -n mingw64-directx-headers
Official DirectX headers available under an open source license

%package -n ucrt64-directx-headers
Summary:        Official DirectX headers available under an open source license

%description -n ucrt64-directx-headers
Official DirectX headers available under an open source license


%prep
%oreon_sha256

%autosetup -p1
# Change EOL encoding
for i in LICENSE README.md ; do
  sed -i -e 's/\r$//' ${i}
  touch -r SECURITY.md ${i}
done


%build
%meson \
 %{?!_with_test:-Dbuild-test=false}

%meson_build

%mingw_meson \
 %{?!_with_test:-Dbuild-test=false}

%mingw_ninja


%install
%meson_install

%mingw_ninja_install
%oreon_autosplit \
  opt:mingw64-directx-headers:%{mingw64_libdir}/pkgconfig/DirectX-Headers.pc \
  opt:mingw64-directx-headers:%{mingw64_libdir}/libDirectX-Guids.a \
  opt:mingw64-directx-headers:%{mingw64_libdir}/libd3dx12-format-properties.a \
  opt:mingw64-directx-headers:%{mingw64_includedir}/composition \
  opt:mingw64-directx-headers:%{mingw64_includedir}/wsl \
  opt:mingw64-directx-headers:%{mingw64_includedir}/dxguids \
  opt:mingw64-directx-headers:%{mingw64_includedir}/directx \
  opt:ucrt64-directx-headers:%{ucrt64_libdir}/pkgconfig/DirectX-Headers.pc \
  opt:ucrt64-directx-headers:%{ucrt64_libdir}/libDirectX-Guids.a \
  opt:ucrt64-directx-headers:%{ucrt64_libdir}/libd3dx12-format-properties.a \
  opt:ucrt64-directx-headers:%{ucrt64_includedir}/composition \
  opt:ucrt64-directx-headers:%{ucrt64_includedir}/wsl \
  opt:ucrt64-directx-headers:%{ucrt64_includedir}/dxguids \
  opt:ucrt64-directx-headers:%{ucrt64_includedir}/directx \
  opt:mingw32-directx-headers:%{mingw32_libdir}/pkgconfig/DirectX-Headers.pc \
  opt:mingw32-directx-headers:%{mingw32_libdir}/libDirectX-Guids.a \
  opt:mingw32-directx-headers:%{mingw32_libdir}/libd3dx12-format-properties.a \
  opt:mingw32-directx-headers:%{mingw32_includedir}/composition \
  opt:mingw32-directx-headers:%{mingw32_includedir}/wsl \
  opt:mingw32-directx-headers:%{mingw32_includedir}/dxguids \
  opt:mingw32-directx-headers:%{mingw32_includedir}/directx

%check
%{?_with_test:
%meson_test
}


%oreon_files devel
%license LICENSE
%doc README.md SECURITY.md

%oreon_files -n mingw32-directx-headers
%doc README.md SECURITY.md
%license LICENSE

%oreon_files -n mingw64-directx-headers
%doc README.md SECURITY.md
%license LICENSE

%oreon_files -n ucrt64-directx-headers
%doc README.md SECURITY.md
%license LICENSE

%changelog
%autochangelog
