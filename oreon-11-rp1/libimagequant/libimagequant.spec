# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2464a3e922b5a220b633d674062b82f0670114f8f3dd30d1935a621c95965f1b
%global source1_hash cb9baa9bfb7bc78b354091ba29aa88547f650c1171341e025ce8132b4135e2b4
%global source2_hash 2befd858060aaf8de070d6a28896b03787267fb21695888c4ea65570766d82dd
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond check 1

Name:           libimagequant
Version:        4.4.1
Release:        1%{?dist}
Summary:        Library for high-quality conversion of RGBA images to 8-bit indexed-color images

License:        GPL-3.0-or-later AND ISC AND BSD-2-Clause
URL:            https://pngquant.org/lib/
Source0:        https://github.com/ImageOptim/libimagequant/archive/%{version}/%{name}-%{version}.tar.gz
Source1:        %{name}-%{version}-Cargo.lock
Source2:        https://tarballs.oreonhq.com/%{name}-%{version}-vendor.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  cargo
BuildRequires:  rustc
BuildRequires:  cargo-c

%description
Library for high-quality conversion of RGBA images to 8-bit indexed-color
palette images.

%package        devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    devel
Development files for %{name}.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
echo '%{source2_hash}  %{SOURCE2}' | sha256sum -c -
%autosetup -n %{name}-%{version} -p1
cp -f %{SOURCE1} Cargo.lock
tar -xf %{SOURCE2}

%build
%oreon_cargo_prep vendor
cd imagequant-sys
cargo cbuild --release --offline --locked --prefix %{_prefix} --libdir %{_libdir}

%install
cd imagequant-sys
cargo cinstall --release --offline --locked --prefix %{_prefix} --libdir %{_libdir} --destdir %{buildroot}
rm -f %{buildroot}%{_libdir}/%{name}.a
cd ..
%oreon_autosplit \
  nodevel \
  opt:devel:%{_libdir}/%{name}.so \
  opt:devel:%{_libdir}/pkgconfig/imagequant.pc \
  opt:devel:%{_includedir}/%{name}.h

%if %{with check}
%check
cd imagequant-sys
cargo ctest --release --offline --locked
%endif

%oreon_files
%license COPYRIGHT
%doc README.md CHANGELOG

%oreon_files devel

%changelog
%autochangelog
