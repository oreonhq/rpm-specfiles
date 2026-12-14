# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 03e8223034b4a874c1c0022672aead4e6d7ed792bb418be3c5616f6494eb14cc
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname durationpy
%global pypi_name durationpy

Name:           python-%{srcname}
Version:        0.12
Release:        1%{?dist}
Summary:        Module for converting between datetime.timedelta and Go's Duration strings
License:        MIT
URL:            https://github.com/icholy/durationpy
Source0:        https://files.pythonhosted.org/packages/source/d/durationpy/durationpy-%{version}.tar.gz
BuildArch:      noarch

%description
Module for converting between datetime.timedelta and Go's Duration strings.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Module for converting between datetime.timedelta and Go's Duration strings.

%prep
%oreon_sha256
%autosetup -n %{pypi_name}-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l '*' +auto

%if %{with check}
%check
%pytest
%endif

%files -n python3-%{srcname} -f %{pyproject_files}
%doc README.md

%changelog
%autochangelog
