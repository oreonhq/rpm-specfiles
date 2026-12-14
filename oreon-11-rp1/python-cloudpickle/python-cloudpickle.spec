# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash cbe9fde14429a5db009ea05ce94e5182cf998c97b96918d50c10f73f9c2f4f33
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname cloudpickle
%global pypi_name cloudpickle

Name:           python-%{srcname}
Version:        3.1.3
Release:        1%{?dist}
Summary:        Pickler class to extend the standard pickle.Pickler functionality
License:        BSD-3-Clause
URL:            https://github.com/cloudpipe/cloudpickle
Source0:        https://files.pythonhosted.org/packages/source/c/cloudpickle/cloudpickle-%{version}.tar.gz
BuildArch:      noarch

%description
Pickler class to extend the standard pickle.Pickler functionality.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Pickler class to extend the standard pickle.Pickler functionality.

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
