# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f09c49f0618660ca11fc6d9580ddde904c7224d4c6d0f6f2d1f9bcdc9102c9aa

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           chrpath
Version:        0.18
Release:        1%{?dist}
Summary:        Modify rpath of compiled programs
License:        GPL-2.0-or-later
URL:            https://tracker.debian.org/pkg/chrpath
Source0:        https://deb.debian.org/debian/pool/main/c/chrpath/chrpath_%{version}.orig.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  make

%description
chrpath allows you to modify the dynamic library load path (rpath) of
compiled programs.  Currently, only removing and modifying the rpath
is supported.

%prep
%oreon_sha256
%autosetup -n chrpath

%build
sed -i 's/AM_CONFIG_HEADER/AC_CONFIG_HEADERS/' configure.ac
autoreconf -fi
%configure
%make_build

%install
%make_install
rm -fr %{buildroot}%{_prefix}/doc

%check
make check

%files
%doc AUTHORS README NEWS ChangeLog*
%license COPYING
%{_bindir}/chrpath
%{_mandir}/man1/chrpath.1*

%changelog
%autochangelog
