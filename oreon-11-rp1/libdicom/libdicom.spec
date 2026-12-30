# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 75f1167f5153c659cdd58f2b432d2592bf0477abe0087e195bc621b5594ef10a
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           libdicom
Version:        1.3.0
Release:        1%{?dist}
Summary:        C library and tools for reading DICOM data sets

License:        MIT
URL:            https://github.com/ImagingDataCommons/%{name}
Source0:        https://github.com/ImagingDataCommons/%{name}/releases/download/v%{version}/%{name}-%{version}.tar.xz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  meson
BuildRequires:  pkgconfig(check)
BuildRequires:  uthash-static

%description
libdicom is a C library and a set of tools for reading files that
follow the DICOM medical imaging standard.  It allows random access to
individual frame items of Pixel Data elements, permitting efficient
processing of large DICOM images.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package doc
Summary:        Documentation for %{name}
BuildArch:      noarch

%description doc
The %{name}-doc package contains documentation for developing
applications that use %{name}.

%package tools
Summary:        Tools for decoding DICOM files

%description tools
The %{name}-tools package contains tools for decoding DICOM files.

%prep
%oreon_sha256
%autosetup -p1

%build
%meson
%meson_build

%install
%meson_install
%oreon_autosplit \
  tools:%{_bindir} \
  tools:%{_mandir}/man1

%check
%meson_test

%oreon_files
%license LICENSE

%oreon_files devel

%oreon_files doc
%license LICENSE
%doc README.md doc/source

%oreon_files tools

%changelog
%autochangelog
