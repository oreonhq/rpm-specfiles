# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7c19f1d46f8accf55a4617a6116e1ade64840870f397b846a2c53fb9019414ba
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname pydantic
%global pypi_name pydantic

Name:           python-%{srcname}
Version:        2.14.4
Release:        1%{?dist}
Summary:        Data validation using Python type hints
License:        MIT
URL:            https://github.com/pydantic/pydantic
Source0:        https://files.pythonhosted.org/packages/source/p/pydantic/pydantic-%{version}.tar.gz
BuildArch:      noarch

%description
Data validation using Python type hints.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Data validation using Python type hints.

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
%doc HISTORY.md README.md

%changelog
%autochangelog
