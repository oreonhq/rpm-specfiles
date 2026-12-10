# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9ee495877e7edb77e0782d8f5523088e22a1c80e95a14c91edefb49b0e84a95c
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-pyproject-api
Version:        1.12.7
Release:        %{autorelease}
Summary:        API to interact with the python pyproject.toml based projects
License:        MIT
URL:            https://pyproject-api.readthedocs.io
Source0:        %{pypi_source pyproject_api}
BuildArch:      noarch

%global common_description %{expand:
API to interact with the python pyproject.toml based projects.
}

%description %{common_description}

%package -n python3-pyproject-api
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel
BuildRequires:  python3-sbom+hatch

%description -n python3-pyproject-api %{common_description}

%prep
%oreon_sha256
%autosetup -n pyproject_api-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l pyproject_api

%check
%pyproject_check_import -t

%files -n python3-pyproject-api -f %{pyproject_files}
%doc README.md

%changelog
%autochangelog
