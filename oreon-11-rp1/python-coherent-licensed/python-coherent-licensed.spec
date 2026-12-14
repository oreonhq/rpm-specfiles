# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d8071403ce742d3ac3592ddc4fb7057a46caffb415b928b4d52802e5f208416d
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname coherent-licensed
%global pypi_name coherent_licensed

Name:           python-%{srcname}
Version:        0.5.2
Release:        1%{?dist}
Summary:        License management tooling for Coherent System and skeleton projects
License:        MIT
URL:            https://github.com/coherent-oss/coherent.licensed
Source0:        https://files.pythonhosted.org/packages/source/c/coherent.licensed/coherent_licensed-%{version}.tar.gz
BuildArch:      noarch

%description
License management tooling for Coherent System and skeleton projects.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
License management tooling for Coherent System and skeleton projects.

%prep
%oreon_sha256
%autosetup -n %{pypi_name}-%{version}
%pyproject_patch_dependency flit_core:drop_upper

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
