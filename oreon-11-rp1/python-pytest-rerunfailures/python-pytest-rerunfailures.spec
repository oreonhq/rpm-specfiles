# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6956ddfb65ca1d07e7e3d99e2c5359d82300f4cb062e6049563bd2c106f72d5c
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-pytest-rerunfailures
Version:        16.7
Release:        %{autorelease}
Summary:        pytest plugin to re-run tests to eliminate flaky failures
License:        MIT
URL:            https://github.com/pytest-dev/pytest-rerunfailures
Source0:        %{pypi_source pytest_rerunfailures}
BuildArch:      noarch

%global common_description %{expand:
pytest plugin to re-run tests to eliminate flaky failures.
}

%description %{common_description}

%package -n python3-pytest-rerunfailures
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-pytest-rerunfailures %{common_description}

%prep
%oreon_sha256
%autosetup -n pytest_rerunfailures-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l pytest_rerunfailures

%check
%pyproject_check_import -t

%files -n python3-pytest-rerunfailures -f %{pyproject_files}
%doc CHANGES.rst README.rst

%changelog
%autochangelog
