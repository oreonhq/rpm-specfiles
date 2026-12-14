# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 918232976c9910d079ef74b3266ff9ef674228609aa56e67718b3992940a823f
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname yamlloader
%global pypi_name yamlloader

Name:           python-%{srcname}
Version:        1.6.0
Release:        1%{?dist}
Summary:        Ordered YAML loader and dumper for PyYAML
License:        MIT
URL:            https://github.com/Phynix/yamlloader
Source0:        https://files.pythonhosted.org/packages/source/y/yamlloader/yamlloader-%{version}.tar.gz
BuildArch:      noarch

%description
Ordered YAML loader and dumper for PyYAML.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Ordered YAML loader and dumper for PyYAML.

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
