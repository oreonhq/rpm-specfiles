# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1dbc89ada373b43cc9130b47ad3f575117583ca74715e952046c88a121a2a469

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           f2fs-tools
Version:        1.17.0
Release:        1%{?dist}
Summary:        Tools for Flash-Friendly File System (F2FS)
License:        GPL-2.0-only
URL:            https://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs-tools.git
Source0:        https://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs-tools.git/snapshot/%{name}-%{version}.tar.gz
Patch0:         f2fs-tools-1.17.0-falloc.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  make
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  pkgconf
BuildRequires:  pkgconfig(blkid)
BuildRequires:  pkgconfig(uuid)
BuildRequires:  pkgconfig(libselinux)
BuildRequires:  lz4-devel
BuildRequires:  lzo-devel

%description
Tools for the Flash-Friendly File System (F2FS), including mkfs.f2fs,
fsck.f2fs and related utilities.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Libraries and header files for developing applications that use %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
autoreconf -fi
%configure --disable-static
%make_build

%install
%make_install
find %{buildroot} -name '*.la' -delete
%oreon_autosplit

%oreon_files
%license COPYING
%doc AUTHORS ChangeLog

%oreon_files devel

%changelog
%autochangelog
