# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 8dbca0739d487e5bd35ab3ca4b36e11c4078f3a234bfce294b0a0291363404de
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname shellingham
%global pypi_name shellingham

Name:           python-%{srcname}
Version:        1.5.4
Release:        1%{?dist}
Summary:        Tool to Detect Surrounding Shell
License:        ISC
URL:            https://github.com/sarugaku/shellingham
Source0:        https://files.pythonhosted.org/packages/source/s/shellingham/shellingham-%{version}.tar.gz
BuildArch:      noarch

%description
Tool to Detect Surrounding Shell.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Tool to Detect Surrounding Shell.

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
%doc README.rst

%changelog
%autochangelog
