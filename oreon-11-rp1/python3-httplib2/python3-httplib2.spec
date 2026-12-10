# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 37900eb8a74576bd99fc39ae1dc8409f95f965d45b56cbcb2194bb55f58a90e1
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: python3-httplib2
Version: 0.32.1
Release: 1%{?dist}
Summary: Comprehensive HTTP client library
License: MIT
URL: https://github.com/httplib2/httplib2
Source0: https://files.pythonhosted.org/packages/93/da/affa4b2adc11468c7d88d9b4258cac432479046edcf212284b55d4528593/httplib2-%{version}.tar.gz
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-setuptools
BuildRequires: python3-wheel
BuildRequires: python3dist(pyparsing) >= 3.1
Requires: python3
Requires: python3dist(pyparsing) >= 3.1
Requires: python3dist(pyparsing) < 4
Requires: python3.15dist(pyparsing) >= 3.1
Requires: python3.15dist(pyparsing) < 4
Provides: python3dist(httplib2) = %{version}
Provides: python3.15dist(httplib2) = %{version}

%description
Comprehensive HTTP client library.

%prep
%oreon_sha256
%autosetup -n httplib2-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
python3 -c 'import httplib2'

%files -f %{_builddir}/%{name}.files

%changelog
%autochangelog
