# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b862b3207e482f9259be0f9bde70c009e632969d0caf35807143c80153182dfb
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           zxing-cpp
Version:        3.2.2
Release:        %{autorelease}
Summary:        C++ port of the ZXing ("Zebra Crossing") barcode scanning library

License:        Apache-2.0 AND MIT
URL:            https://github.com/zxing-cpp/zxing-cpp
Source0:        %{url}/releases/download/v%{version}/%{name}-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc-c++
BuildRequires:  cmake
BuildRequires:  cmake(fmt)

%description
ZXing-C++ ("zebra crossing") is an open-source, multi-format 1D/2D barcode
image processing library implemented in C++.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package -n     python3-%{name}
Summary:        Python bindings for the %{name} barcode library

BuildRequires:  python3-devel
BuildRequires:  python3-nanobind-devel
BuildRequires:  ninja-build

Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       python3dist(zxing-cpp) = %{version}

%description -n python3-%{name}
%{summary}.

%prep
%oreon_sha256
%autosetup -p1

%build
%cmake \
    -DZXING_DEPENDENCIES=LOCAL \
    -DZXING_EXAMPLES=OFF \
    -DZXING_WRITERS=BOTH \
    -DZXING_USE_BUNDLED_ZINT=ON \
    -DZXING_PYTHON_MODULE=ON \
    -DZXING_PYTHON_INSTALL_LIBDIR=%{python3_sitearch}/zxingcpp \
    -Dnanobind_DIR=$(%{python3} -m nanobind --cmake_dir) \
    -DCMAKE_SKIP_INSTALL_RPATH=ON \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo
%cmake_build

%install
%cmake_install
%oreon_autosplit \
  python3-%{name}:%{python3_sitearch}

%check
%ctest

%oreon_files
%license LICENSE

%oreon_files devel
%doc README.md

%oreon_files -n python3-%{name}


%changelog
%autochangelog
