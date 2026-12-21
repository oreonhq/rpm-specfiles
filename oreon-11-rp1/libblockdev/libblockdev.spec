# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 65ef9a37babd44b85b8ff9b273f90f9f7d5f8ff7b0c76a8edb69240325fd83f4

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libblockdev
Version:        3.4.0
Release:        1%{?dist}
Summary:        Library for manipulating block devices
License:        LGPL-2.1-or-later
URL:            https://github.com/storaged-project/libblockdev
Source0:        https://github.com/storaged-project/libblockdev/releases/download/%{version}/%{name}-%{version}.tar.gz

Provides:       libblockdev-lvm = %{version}-%{release}
Provides:       python3-blockdev = %{version}-%{release}

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  bash
BuildRequires:  pkgconf
BuildRequires:  python3-devel
BuildRequires:  automake
BuildRequires:  autoconf
BuildRequires:  libtool
BuildRequires:  gobject-introspection-devel
BuildRequires:  cryptsetup-devel
BuildRequires:  e2fsprogs-devel
BuildRequires:  glib2-devel
BuildRequires:  json-glib-devel
BuildRequires:  keyutils-libs-devel
BuildRequires:  kmod-devel
BuildRequires:  libbytesize-devel
BuildRequires:  libnvme-devel
BuildRequires:  libyaml-devel
BuildRequires:  kernel-headers
BuildRequires:  lvm2-devel
BuildRequires:  parted-devel
BuildRequires:  pcre2-devel
BuildRequires:  libfdisk-devel
BuildRequires:  libatasmart-devel

%description
A library for low-level manipulation of block devices and storage technologies.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Development files for %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
export CFLAGS="%{?build_cflags} -Wno-error=typedef-redefinition -Wno-error=unused-variable"
%configure \
  --disable-static \
  --without-escrow \
  --with-smart \
  --without-nvdimm \
  --without-gtk-doc
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
%oreon_autosplit

%ldconfig_scriptlets

%oreon_files
%license LICENSE

%oreon_files devel

%changelog
%autochangelog
