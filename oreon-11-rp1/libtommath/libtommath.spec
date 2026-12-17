%global source0_hash 296272d93435991308eb73607600c034b558807a07e829e751142e65ccfa9d08
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libtommath
Version:        1.3.0
Release:        1%{?dist}
Summary:        Portable number theoretic multiple-precision integer library
License:        Unlicense
URL:            https://www.libtom.net/LibTomMath
Source0:        https://github.com/libtom/libtommath/releases/download/v%{version}/ltm-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang

%description
A free open source portable number theoretic multiple-precision integer
library written entirely in C.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers, pkg-config and CMake files for developing with %{name}.

%prep
%oreon_sha256
%autosetup -n libtommath-%{version} -p1

%build
%oreon_cmake \
  -DBUILD_SHARED_LIBS=ON \
  -DBUILD_TESTING=ON \
  -DENABLE_CCACHE=OFF
%oreon_cmake_build

%install
%oreon_cmake_install
%oreon_autosplit

%check
%oreon_ctest

%oreon_files
%license LICENSE

%oreon_files devel

%changelog
%autochangelog
