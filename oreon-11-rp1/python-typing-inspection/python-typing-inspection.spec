# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7f16c411e7930dc79596d42ab44672a3fe5f60eb34b781a1647e7872363120c7
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname typing-inspection
%global pypi_name typing_inspection

Name:           python-%{srcname}
Version:        0.4.5
Release:        1%{?dist}
Summary:        Runtime typing introspection tools
License:        MIT
URL:            https://github.com/pydantic/typing-inspection
Source0:        https://files.pythonhosted.org/packages/source/t/typing-inspection/typing_inspection-%{version}.tar.gz
BuildArch:      noarch

%description
Runtime typing introspection tools.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Runtime typing introspection tools.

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
