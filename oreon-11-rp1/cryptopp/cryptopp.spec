# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4cc0ccc324625b80b695fcd3dee63a66f1a460d3e51b71640cdbfc4cd1a3779c

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           cryptopp
Version:        8.9.0
Release:        1%{?dist}
Summary:        C++ class library of cryptographic schemes
License:        BSL-1.0
URL:            https://cryptopp.com
Source0:        https://github.com/weidai11/cryptopp/releases/download/CRYPTOPP_8_9_0/cryptopp890.zip

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  unzip

%description
Crypto++ is a C++ class library of cryptographic schemes.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}
Provides:       libcryptopp-devel = %{version}-%{release}
Provides:       libcryptopp-devel%{?_isa} = %{version}-%{release}

%description devel
Headers and the pkg-config file for cryptopp.

%package tests
Summary:        Test program and data for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description tests
The cryptest program and its test vectors.

%prep
%oreon_sha256
%autosetup -c -n cryptopp-%{version} -p1

%build
export CXXFLAGS="%{optflags} -fno-strict-aliasing"
%make_build -f GNUmakefile all shared libcryptopp.pc PREFIX=%{_prefix} LIBDIR=%{_libdir} LDCONF=true

%install
%make_install -f GNUmakefile PREFIX=%{_prefix} LIBDIR=%{_libdir} DESTDIR=%{buildroot} LDCONF=true
rm -f %{buildroot}%{_libdir}/libcryptopp.a

%check
%make_build -f GNUmakefile test PREFIX=%{_prefix} LIBDIR=%{_libdir} LDCONF=true

%oreon_autosplit \
  tests:%{_bindir}/cryptest.exe \
  tests:%{_datadir}/cryptopp

%ldconfig_scriptlets

%oreon_files
%license License.txt
%doc Readme.txt

%oreon_files devel

%oreon_files tests

%changelog
%autochangelog
