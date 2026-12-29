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
BuildRequires:  pybind11-devel
BuildRequires:  chrpath
BuildRequires:  ninja-build

Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n python3-%{name}
%{summary}.

%prep
%oreon_sha256
%autosetup -p1

sed -r -i 's@(COMMAND )python@\1%{python3}@' wrappers/python/CMakeLists.txt
sed -r -i '/cmake/d' wrappers/python/pyproject.toml

sed -i 's/pybind11\[global\]/pybind11/' wrappers/python/pyproject.toml

%generate_buildrequires
%pyproject_buildrequires -d wrappers/python -r

%build
%cmake \
    -DZXING_DEPENDENCIES=LOCAL \
    -DBUILD_EXAMPLES=OFF \
    -DBUILD_PYTHON_MODULE=ON \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo
%cmake_build
pushd wrappers/python
export VERBOSE=1
%pyproject_wheel
popd

%install
%cmake_install
pushd wrappers/python
%pyproject_install
popd
install -t '%{buildroot}%{python3_sitearch}' -p \
    %{_vpath_builddir}/wrappers/python/zxingcpp.*.so
chrpath --delete %{buildroot}%{python3_sitearch}/zxingcpp.*.so
pushd wrappers/python
%pyproject_save_files zxingcpp
popd
%oreon_autosplit \
  opt:python3-%{name}:%{_libdir}/zxingcpp* \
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
