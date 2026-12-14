# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4f626400e41ab1e4317b886db5b5df1afa517e8e4faa80fd4378fd22b0bcd055
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           ledmon
Version:        1.1.0
Release:        1%{?dist}
Summary:        Enclosure LED utilities
License:        GPL-2.0-only
URL:            https://github.com/md-raid-utilities/ledmon
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  autoconf
BuildRequires:  autoconf-archive
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  sg3_utils-devel
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pciutils-devel
BuildRequires:  check-devel
BuildRequires:  systemd-devel

%description
The ledmon and ledctl utilities control the LEDs of enclosure and drive slots,
such as those of RAID and storage enclosures, through SGPIO, SES and VMD.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers and the library for developing applications that use libled.

%prep
%oreon_sha256
%autosetup -p1
./autogen.sh

%build
export CFLAGS="%{build_cflags} -I$(pwd)/src/lib/include"
%oreon_configure \
    --enable-systemd \
    --enable-library \
    --enable-test
%oreon_make

%install
%oreon_make_install
%oreon_autosplit

%oreon_files
%license COPYING COPYING.LIB

%oreon_files devel

%changelog
%autochangelog
