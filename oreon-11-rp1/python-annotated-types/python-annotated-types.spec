# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 13b2beaad985e05e2d6407ee4c4f35590b11f8d693a258a561055cac8f64cab7
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname annotated-types
%global pypi_name annotated_types

Name:           python-%{srcname}
Version:        0.8.0
Release:        1%{?dist}
Summary:        Reusable constraint types to use with typing.Annotated
License:        MIT
URL:            https://github.com/annotated-types/annotated-types
Source0:        https://files.pythonhosted.org/packages/source/a/annotated-types/annotated_types-%{version}.tar.gz
BuildArch:      noarch

%description
Reusable constraint types to use with typing.Annotated.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Reusable constraint types to use with typing.Annotated.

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
