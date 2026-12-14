# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 01080674ad7ac6182429c918a79de92da789bb448acc02fc0b620b1abd6b6137
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond check %{?with_bootstrap:0}%{!?with_bootstrap:1}

%global srcname threadpoolctl
%global pypi_name threadpoolctl

Name:           python-%{srcname}
Version:        3.8.0
Release:        1%{?dist}
Summary:        threadpoolctl
License:        BSD-3-Clause
URL:            https://github.com/joblib/threadpoolctl
Source0:        https://files.pythonhosted.org/packages/source/t/threadpoolctl/threadpoolctl-%{version}.tar.gz
BuildArch:      noarch

%description
threadpoolctl.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
%if %{with check}
BuildRequires:  python3-pytest
BuildRequires:  python3-pytest-cov
%endif

%description -n python3-%{srcname}
threadpoolctl.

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
export CI=true
%pytest --no-cov -ra tests/ -k 'not test_architecture and not test_command_line' --deselect "tests/test_threadpoolctl.py::test_controller_info_actualized"
%endif

%files -n python3-%{srcname} -f %{pyproject_files}
%doc README.md

%changelog
%autochangelog
