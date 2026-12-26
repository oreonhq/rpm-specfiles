# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash c21e0ccf0d15e668ade31fe4d4c424ef6be006b85f63603b6f965f4c5a6f3121

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           b43-fwcutter
Version:        021
Release:        1%{?dist}
Summary:        Firmware extraction tool for Broadcom wireless driver
License:        BSD-2-Clause
URL:            https://bues.ch/b43/fwcutter/
Source0:        https://bues.ch/b43/fwcutter/%{name}-%{version}.tar.xz
Source1:        README.too

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  make

%description
This package contains the 'b43-fwcutter' tool which is used to
extract firmware for the Broadcom network devices.

See the README.too file shipped in the package's documentation for
instructions on using this tool.

%prep
%oreon_sha256
%autosetup -p1
cp %{SOURCE1} .

%build
%set_build_flags
%make_build CC="%{__cc}"

%install
install -D -m0755 b43-fwcutter %{buildroot}%{_bindir}/b43-fwcutter
install -D -m0644 b43-fwcutter.1 %{buildroot}%{_mandir}/man1/b43-fwcutter.1
%oreon_filelist

%files -f %{_builddir}/%{name}.files
%license COPYING
%doc README README.too

%changelog
%autochangelog
