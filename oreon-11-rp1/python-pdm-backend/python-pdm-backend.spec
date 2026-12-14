# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7953b994563d3151755e3364b9d0cfe817ed0eaecdf27c8f777f412d26bcd98a
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname pdm-backend
%global pypi_name pdm_backend

Name:           python-%{srcname}
Version:        2.5.0
Release:        1%{?dist}
Summary:        The build backend used by PDM that supports latest packaging standards
License:        MIT
URL:            https://github.com/pdm-project/pdm-backend
Source0:        https://files.pythonhosted.org/packages/source/p/pdm-backend/pdm_backend-%{version}.tar.gz
BuildArch:      noarch

%description
The build backend used by PDM that supports latest packaging standards.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
The build backend used by PDM that supports latest packaging standards.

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
