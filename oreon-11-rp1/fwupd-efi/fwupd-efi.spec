# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b1a92713659b5ffe6adae7a53adae6f353f07cfcc668736d38d217ec53fa022b
%global oreon_bootstrap %{nil}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name: fwupd-efi
Version: 1.9
Release: 1%{?dist}
Summary: Firmware update EFI binaries
License: LGPL-2.1-or-later
URL: https://github.com/fwupd/fwupd-efi
Source0: https://github.com/fwupd/fwupd-efi/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires: oreon-rpm-macros
%if %{without bootstrap} && !0%{?bootstrap}
BuildRequires: gcc
BuildRequires: glibc-devel
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: pesign
BuildRequires: python3-pefile
BuildRequires: gnu-efi-devel >= 3.0.18
%endif

%description
fwupd-efi provides the EFI binary used by fwupd to apply UEFI capsule firmware
updates.

%prep
%oreon_sha256
%autosetup -n fwupd-efi-%{version} -p1

%build
%oreon_meson -Defi_sbat_distro_id="oreon" -Defi_sbat_distro_summary="Oreon" -Defi_sbat_distro_pkgname="%{name}" -Defi_sbat_distro_version="%{version}-%{release}" -Defi_sbat_distro_url="https://github.com/oreonhq/rpm-specfiles" -Dgenpeimg=disabled
%oreon_meson_build

%install
%oreon_meson_install
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%dir %{_libexecdir}/fwupd
%dir %{_libexecdir}/fwupd/efi
%license COPYING
%doc README.md AUTHORS
