# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash da858185edee37877c98951e12926970372eed45f209ef54a56b32013667bf9b

Name: unicode-cldr-common
Version: 47
Release: 1%{?dist}
Summary: Common data from the Unicode CLDR
License: Unicode-DFS-2016
URL: https://cldr.unicode.org
Source0: https://github.com/unicode-org/cldr/archive/refs/tags/release-%{version}.tar.gz
BuildArch: noarch

BuildRequires: oreon-rpm-macros

%description
The Unicode Common Locale Data Repository common data set, including
emoji annotations used by input methods.

%prep
%oreon_sha256
%autosetup -n cldr-release-%{version} -p1

%build

%install
install -dpm0755 %{buildroot}%{_datadir}/unicode/cldr
cp -a common %{buildroot}%{_datadir}/unicode/cldr/

%files
%license LICENSE
%dir %{_datadir}/unicode
%{_datadir}/unicode/cldr/

%changelog
%autochangelog
