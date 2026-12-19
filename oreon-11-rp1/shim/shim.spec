# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 46319cd228d8f2c06c744241c0f342412329a7c630436fce7f82cf6936b1d603

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global debug_package %{nil}
%global _lto_cflags %{nil}
%global shim_commit_id afc49558b34548644c1cd0ad1b6526a9470182ed
%global efidir oreon

%ifarch x86_64
%global efiarch x64
%global efiarch_upper X64
%endif
%ifarch aarch64
%global efiarch aa64
%global efiarch_upper AA64
%endif

Name:           shim
Version:        16.1
Release:        1%{?dist}
Summary:        First-stage UEFI bootloader
License:        BSD-2-Clause AND OpenSSL
URL:            https://github.com/rhboot/shim
ExclusiveArch:  x86_64 aarch64

Source0:        https://github.com/rhboot/shim/releases/download/%{version}/shim-%{version}.tar.bz2
Source1:        oreonsecurebootca.cer
Source10:       BOOTAA64.CSV
Source12:       BOOTX64.CSV
Patch0:         0001-Fix-build-with-binutils-2.46.patch

BuildRequires:  oreon-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  elfutils-libelf-devel
BuildRequires:  openssl-devel
BuildRequires:  openssl
BuildRequires:  dos2unix
BuildRequires:  findutils
BuildRequires:  efi-filesystem
BuildRequires:  efi-srpm-macros

%description
Initial UEFI bootloader that handles chaining to a trusted full bootloader
under Secure Boot environments.

%package -n shim-%{efiarch}
Summary:        First-stage UEFI bootloader for %{efiarch}
Provides:       shim = %{version}-%{release}
Provides:       bundled(openssl) = 1.0.2j
Requires:       efi-filesystem

%description -n shim-%{efiarch}
Initial UEFI bootloader for %{efiarch} systems.

%prep
%oreon_sha256
%autosetup -p1
mkdir -p build-%{efiarch}

%build
cd build-%{efiarch}
make TOPDIR=.. -f ../Makefile \
  COMMIT_ID=%{shim_commit_id} \
  EFIDIR=%{efidir} \
  PKGNAME=shim \
  RELEASE=%{release} \
  ENABLE_SHIM_HASH=true \
  VENDOR_CERT_FILE=%{SOURCE1} \
  DEFAULT_LOADER='\\grub%{efiarch}.efi' \
  %{?_smp_mflags} \
  all

%install
install -d -m 0700 %{buildroot}/boot/efi/EFI/%{efidir}
install -d -m 0700 %{buildroot}/boot/efi/EFI/BOOT
install -m 0700 build-%{efiarch}/shim%{efiarch}.efi %{buildroot}/boot/efi/EFI/%{efidir}/shim%{efiarch}.efi
install -m 0700 build-%{efiarch}/shim%{efiarch}.efi %{buildroot}/boot/efi/EFI/BOOT/BOOT%{efiarch_upper}.EFI
install -m 0700 build-%{efiarch}/mm%{efiarch}.efi %{buildroot}/boot/efi/EFI/%{efidir}/mm%{efiarch}.efi
install -m 0700 build-%{efiarch}/fb%{efiarch}.efi %{buildroot}/boot/efi/EFI/BOOT/fb%{efiarch}.efi
%ifarch x86_64
install -m 0644 %{SOURCE12} %{buildroot}/boot/efi/EFI/%{efidir}/BOOTX64.CSV
%endif
%ifarch aarch64
install -m 0644 %{SOURCE10} %{buildroot}/boot/efi/EFI/%{efidir}/BOOTAA64.CSV
%endif
%oreon_filelist

%files -n shim-%{efiarch}
%license COPYRIGHT
/boot/efi/EFI/%{efidir}/shim%{efiarch}.efi
/boot/efi/EFI/%{efidir}/mm%{efiarch}.efi
/boot/efi/EFI/%{efidir}/BOOT%{efiarch_upper}.CSV
/boot/efi/EFI/BOOT/BOOT%{efiarch_upper}.EFI
/boot/efi/EFI/BOOT/fb%{efiarch}.efi

%changelog
%autochangelog
