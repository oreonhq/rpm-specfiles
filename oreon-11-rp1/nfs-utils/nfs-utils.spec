# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e8413350e44dff59962792ad4470dfaa95c288896dc10f275593bcc04cc58234
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           nfs-utils
Version:        3.2.1
Release:        1%{?dist}
Summary:        Utilities for managing NFS
License:        GPL-2.0-or-later
URL:            https://linux-nfs.org
Source0:        https://cdn.kernel.org/pub/linux/utils/nfs-utils/%{version}/nfs-utils-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  make
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  pkgconf
BuildRequires:  rpcsvc-proto-devel
BuildRequires: rpcgen
BuildRequires:  krb5-devel
BuildRequires:  keyutils-libs-devel
BuildRequires:  libcap-devel
BuildRequires:  libedit-devel
BuildRequires: pkgconfig(readline)
BuildRequires:  libevent-devel
BuildRequires:  libnl3-devel
BuildRequires:  libtirpc-devel
BuildRequires:  libxml2-devel
BuildRequires:  device-mapper-devel
BuildRequires:  sqlite-devel
BuildRequires:  libmount-devel
BuildRequires:  kernel-headers
BuildRequires: pkgconfig(uuid)

Requires:       rpcbind
Requires:       python3

%description
The nfs-utils package provides a daemon for the kernel NFS server and related
tools, which provides a much higher level of performance than the traditional
Linux NFS server used by most users, and the client-side utilities for
mounting and managing NFS filesystems.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Development files for %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
export CFLAGS="%{optflags} -Wno-format-nonliteral -Wno-strict-prototypes"
%oreon_configure \
    --disable-sbin-override \
    --disable-static \
    --enable-blkmapd \
    --enable-junction \
    --enable-libmount-mount \
    --enable-nfsdcltrack \
    --enable-svcgss
%oreon_make

%install
%oreon_make_install
chmod 4755 %{buildroot}%{_bindir}/mount.nfs
%oreon_autosplit

%oreon_files
%license COPYING
%doc README NEWS

%oreon_files devel

%changelog
%autochangelog
