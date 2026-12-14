# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f41ade477d3e252841b2dc89b6085933f598560859fc32413f8b0dab636a8aec
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname narwhals
%global pypi_name narwhals

Name:           python-%{srcname}
Version:        2.31.0
Release:        1%{?dist}
Summary:        Extremely lightweight compatibility layer between dataframe libraries
License:        MIT
URL:            https://github.com/narwhals-dev/narwhals
Source0:        https://files.pythonhosted.org/packages/source/n/narwhals/narwhals-%{version}.tar.gz
BuildArch:      noarch

%description
Extremely lightweight compatibility layer between dataframe libraries.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Extremely lightweight compatibility layer between dataframe libraries.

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
