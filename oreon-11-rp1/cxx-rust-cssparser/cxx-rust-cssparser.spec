# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash c88f883f67d132240f7ef5c8b8fe4f743a79c448b98ac88f2be3b68264840358
%global source1_hash d8a5b4ce10b421d322e493eec72f5bd9a581be1ddb4aaeb8df879c8907585a55

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check

Name:           cxx-rust-cssparser
Version:        1.1.0
Release:        1%{?dist}
Summary:        C++ library for parsing CSS using the Rust cssparser crate
License:        BSD-2-Clause AND CC0-1.0 AND (LGPL-2.1-only OR LGPL-3.0-only) AND Apache-2.0 AND MIT AND MPL-2.0 AND Unicode-3.0 AND Zlib
URL:            https://invent.kde.org/libraries/cxx-rust-cssparser
Source0:        https://download.kde.org/stable/cxx-rust-cssparser/cxx-rust-cssparser-%{version}.tar.xz
Source1:        cxx-rust-cssparser-%{version}-vendor.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconf
BuildRequires:  cargo
BuildRequires:  rust
BuildRequires:  corrosion
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qttools-devel

%description
A C++ library for parsing CSS that uses the Rust cssparser crate internally.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       cmake(cxx-rust-cssparser) = %{version}

%description devel
Headers and CMake config files for cxx-rust-cssparser.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -p1
tar -C rust -xf %{SOURCE1}
mkdir -p rust/.cargo
cat > rust/.cargo/config.toml << EOF
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF

%build
%cmake \
  -DBUILD_TESTING=ON
%cmake_build

%install
%cmake_install

%check
%if %{with check}
export QT_QPA_PLATFORM=offscreen
%ctest
%endif

%ldconfig_scriptlets

%files
%license LICENSES/*
%doc README.md
%{_libdir}/libcxx-rust-cssparser.so.1*

%files devel
%{_includedir}/cxx-rust-cssparser/
%{_libdir}/libcxx-rust-cssparser.so
%{_libdir}/cmake/cxx-rust-cssparser/


%changelog
%autochangelog

