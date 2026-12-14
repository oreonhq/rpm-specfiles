# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 8eb75e904ed4ee5c2ec242fefe85bf04240f685391c4879d8f541d6028ff01f1
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname aiohttp-retry
%global pypi_name aiohttp_retry

Name:           python-%{srcname}
Version:        2.9.1
Release:        1%{?dist}
Summary:        Simple retry client for aiohttp
License:        MIT
URL:            https://github.com/inyutin/aiohttp_retry
Source0:        https://files.pythonhosted.org/packages/source/a/aiohttp-retry/aiohttp_retry-%{version}.tar.gz
BuildArch:      noarch

%description
Simple retry client for aiohttp.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Simple retry client for aiohttp.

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
