# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3a039b00d42d599c1d558cfde30e53b803f3cb4328631b56cd2b154f86998445
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond check %{?with_bootstrap:0}%{!?with_bootstrap:1}

%global srcname xmltodict
%global pypi_name xmltodict

Name:           python-%{srcname}
Version:        1.1.1
Release:        1%{?dist}
Summary:        Makes working with XML feel like you are working with JSON
License:        MIT
URL:            https://github.com/martinblech/xmltodict
Source0:        https://files.pythonhosted.org/packages/source/x/xmltodict/xmltodict-%{version}.tar.gz
BuildArch:      noarch

%description
Makes working with XML feel like you are working with JSON.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
%if %{with check}
BuildRequires:  python3-pytest
%endif

%description -n python3-%{srcname}
Makes working with XML feel like you are working with JSON.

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
%pytest -v tests/ -k 'not test_streaming_memory_usage'
%endif

%files -n python3-%{srcname} -f %{pyproject_files}
%doc README.md

%changelog
%autochangelog
