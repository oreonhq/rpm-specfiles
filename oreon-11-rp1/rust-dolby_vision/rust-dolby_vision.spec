# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a69c9dc08a829eb0292d12259a9ab679c4ccdccbf6f02798e3cf35fbed75192f
%global source1_hash 12e9640c4a48cf02df4aa1b9fc7e9aa22477c7e4b9398c325d0bb70db2a2bcb3
%global source2_hash be21423a9c690398adad1534694b1d75a40c64ccab9703e5e9f5599e70c76d91
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond check 1

%global crate dolby_vision

Name:           rust-dolby_vision
Version:        3.5.0
Release:        %{autorelease}
Summary:        Dolby Vision metadata parsing and writing

License:        MIT
URL:            https://crates.io/crates/dolby_vision
Source0:        https://static.crates.io/crates/%{crate}/%{crate}-%{version}.crate
Source1:        %{crate}-%{version}-Cargo.lock
Source2:        https://tarballs.oreonhq.com/%{crate}-%{version}-vendor.tar.xz
Patch:          dolby_vision-fix-metadata.diff

BuildRequires: oreon-rpm-macros
BuildRequires: clang
BuildRequires: gcc
BuildRequires:  cargo
BuildRequires:  rustc
BuildRequires:  cargo-c
%global _description %{expand:
Dolby Vision metadata parsing and writing.}

%description %{_description}

%package     -n libdovi
Summary:        %{summary}
License:        MIT AND (Apache-2.0 OR MIT) AND (Unlicense OR MIT) AND (Zlib OR Apache-2.0 OR MIT)

%description -n libdovi %{_description}

This package contains the C library.

%oreon_files -n libdovi
%license LICENSE
%doc CHANGELOG.md
%doc README.md

%package     -n libdovi-devel
Summary:        %{summary}
Requires:       libdovi%{?_isa} = %{version}-%{release}

%description -n libdovi-devel %{_description}

This package contains the C library development files.

%oreon_files -n libdovi-devel

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
echo '%{source2_hash}  %{SOURCE2}' | sha256sum -c -
%autosetup -n %{crate}-%{version} -p1
cp -f %{SOURCE1} Cargo.lock
tar -xf %{SOURCE2}

%build
%oreon_cargo_prep vendor
%oreon_cargo_build --all-features
cargo cbuild --release --offline --locked --all-features

%install
cargo cinstall --release --offline --locked --all-features --destdir %{buildroot} --prefix %{_prefix} --libdir %{_libdir}
rm -f %{buildroot}%{_libdir}/libdovi.a

%oreon_autosplit \
  nodevel \
  opt:libdovi-devel:%{_libdir}/libdovi.so \
  opt:libdovi-devel:%{_libdir}/pkgconfig/dovi.pc \
  opt:libdovi-devel:%{_includedir}/libdovi/rpu_parser.h \
  opt:libdovi:/*

%if %{with check}
%check
%oreon_cargo_test --all-features -- --skip rpu::generate::tests::config_with_frame_edits --skip xml::tests::parse
%endif

%changelog

%autochangelog
