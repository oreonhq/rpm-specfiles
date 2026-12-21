# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4ff98151a7feb828a711e2f9d68c6b6065a97c597a81c2cbbd11d7f7edcfe743
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           ccid
Version:        1.8.4
Release:        1%{?dist}
Summary:        USB CCID smart card reader driver
License:        LGPL-2.1-or-later AND ISC
URL:            https://ccid.apdu.fr/
Source0:        https://ccid.apdu.fr/files/ccid-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  meson
BuildRequires:  clang
BuildRequires:  flex
BuildRequires:  perl
BuildRequires:  pcsc-lite-devel
BuildRequires:  libusb1-devel
BuildRequires:  zlib-devel
BuildRequires:  systemd
Provides:       pcsc-ifd-handler
Provides:       pcsc-lite-ccid = %{version}-%{release}
Provides:       bundled(simclist) = 1.6

%description
Generic USB CCID and ICCD driver for pcsc-lite.

%prep
%oreon_sha256
%autosetup

%build
%meson -Dserial=true -Dclass=true -Dpcsclite=true -Dudev-rules=true
%meson_build

%install
%meson_install
%oreon_filelist

%check
so=$(find %{_vpath_builddir} -name 'libccid.so' -print -quit)
test -n "$so"
plist=$(find %{_vpath_builddir} -name Info.plist -print -quit)
test -s "$plist"
twin=$(find %{_vpath_builddir} -name 'libccidtwin.so' -print -quit)
test -n "$twin"

%files -f %{_builddir}/%{name}.files

%changelog
%autochangelog
