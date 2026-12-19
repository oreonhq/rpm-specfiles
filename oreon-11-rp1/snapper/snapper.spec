# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6cd92e2597c35801e4ad9e2b62713db42d8884ef0d9c75d522bca3fbd78b1821

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           snapper
Version:        0.13.2
Release:        1%{?dist}
Summary:        Filesystem snapshot manager
License:        GPL-2.0-only
URL:            https://snapper.io
Source0:        https://github.com/openSUSE/snapper/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  automake
BuildRequires:  autoconf
BuildRequires:  libtool
BuildRequires:  docbook-style-xsl
BuildRequires:  gettext
BuildRequires:  libxslt
BuildRequires:  pkgconf
BuildRequires:  libacl-devel
BuildRequires:  boost-devel
BuildRequires:  btrfs-progs-devel
BuildRequires:  dbus-devel
BuildRequires:  json-c-devel
BuildRequires:  libxml2-devel
BuildRequires:  pam-devel
BuildRequires:  ncurses-devel
BuildRequires:  openssl-devel
BuildRequires:  libmount-devel
BuildRequires:  systemd-devel
BuildRequires:  systemd-rpm-macros

%description
Snapper is a tool for Linux filesystem snapshot management.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Development files for %{name}.

%prep
%oreon_sha256
%autosetup -p1

%build
autoreconf -fi
%configure \
  --disable-ext4 \
  --disable-bcachefs \
  --disable-zypp \
  --with-conf=%{_sysconfdir}/sysconfig
%make_build

%install
%make_install
install -D -m 0644 data/sysconfig.snapper %{buildroot}%{_sysconfdir}/sysconfig/snapper
rm -rf %{buildroot}%{_libdir}/snapper/testsuite
find %{buildroot} -name '*.la' -delete
%oreon_autosplit skip:%{_sysconfdir}/sysconfig/snapper

%ldconfig_scriptlets

%oreon_files
%license COPYING
%config(noreplace) %{_sysconfdir}/sysconfig/snapper

%oreon_files devel

%changelog
%autochangelog
