# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 180a6099044fd393e3913f6b354317e92ff34e6edeab786f2f306afbbe378beb
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: osinfo-db
Version: 20260812
Release: 1%{?dist}
Summary: Osinfo database files
License: LGPL-2.0-or-later
URL: https://libosinfo.org/
Source0: https://gitlab.com/libosinfo/osinfo-db/-/releases/v20260812/downloads/osinfo-db-dist-20260812.tar.xz
BuildArch: noarch

Requires: hwdata

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: make
BuildRequires: gettext
BuildRequires: osinfo-db-tools
%endif

%description
The osinfo database provides information about operating systems and
hypervisor platforms to facilitate the automated configuration and
provisioning of new virtual machines.

%prep
%oreon_sha256
%autosetup -n osinfo-db-%{version} -p1

%build
%oreon_make

%install
%oreon_make_install OSINFO_DB_TARGET="--dir %{_datadir}/osinfo"
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%dir %{_datadir}/osinfo
%license COPYING
