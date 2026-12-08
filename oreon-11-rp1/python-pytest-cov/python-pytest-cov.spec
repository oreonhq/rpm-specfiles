# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 30674f2b5f6351aa09702a9c8c364f6a01c27aae0c1366ae8016160d1efc56b2
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-pytest-cov
Version:        7.1.0
Release:        %{autorelease}
Summary:        Pytest plugin for measuring coverage
License:        MIT
URL:            https://pypi.org/project/pytest-cov/
Source0:        %{pypi_source pytest_cov}
BuildArch:      noarch

%global common_description %{expand:
Pytest plugin for measuring coverage.
}

%description %{common_description}

%package -n python3-pytest-cov
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-pytest-cov %{common_description}

%prep
%oreon_sha256
%autosetup -n pytest_cov-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l pytest_cov

%check
%pyproject_check_import -t

%files -n python3-pytest-cov -f %{pyproject_files}
%doc CHANGELOG.rst README.rst

%changelog
%autochangelog
