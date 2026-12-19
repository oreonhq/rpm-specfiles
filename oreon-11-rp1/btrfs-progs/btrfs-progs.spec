# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d37b63403d25fe025704c758e6a3da0979ae50c30c5f02aa78e4410e7b346e3a

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           btrfs-progs
Version:        7.3
Release:        1%{?dist}
Summary:        Userspace programs for btrfs
License:        GPL-2.0-only AND LGPL-2.1-or-later
URL:            https://btrfs.readthedocs.io/en/latest
Source0:        https://www.kernel.org/pub/linux/kernel/people/kdave/btrfs-progs/btrfs-progs-v%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  automake
BuildRequires:  autoconf
BuildRequires:  pkgconf
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools
BuildRequires:  libacl-devel
BuildRequires:  e2fsprogs-devel
BuildRequires:  kernel-headers
BuildRequires:  lzo-devel
BuildRequires:  systemd-devel
BuildRequires:  libblkid-devel
BuildRequires:  libuuid-devel
BuildRequires:  zlib-devel
BuildRequires:  libzstd-devel

%description
The btrfs-progs package provides all the userspace programs needed to create,
check, modify and correct any inconsistencies in the btrfs filesystem.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Development files for %{name}.

%prep
%oreon_sha256
%autosetup -n %{name}-v%{version} -p1

%build
%configure \
  --disable-backtrace \
  --disable-documentation \
  --enable-python
%make_build

%install
%make_install install_python
install -D -m 0644 btrfs-completion %{buildroot}%{_datadir}/bash-completion/completions/btrfs
find %{buildroot} -name '*.a' -delete
%oreon_autosplit

%ldconfig_scriptlets

%oreon_files
%license COPYING

%oreon_files devel

%changelog
%autochangelog
