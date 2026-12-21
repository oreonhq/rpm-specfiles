# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash dd7258fab7dbc3bedcc94d6e9d4431408e390f080687b3463dbee3147715867f
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-coverage
Version:        7.18.0
Release:        %{autorelease}
Summary:        Code coverage measurement for Python
License:        MIT
URL:            https://github.com/coveragepy/coveragepy
Source0:        %{pypi_source coverage}

%global common_description %{expand:
Code coverage measurement for Python.
}

%description %{common_description}

%package -n python3-coverage
Summary:        %{summary}
BuildRequires: oreon-rpm-macros >= 1-32
BuildRequires:  pyproject-rpm-macros >= 1.24.0-13
BuildRequires:  python3-devel
BuildRequires:  clang
BuildRequires:  gcc

%description -n python3-coverage %{common_description}

%pyproject_extras_subpkg -n python3-coverage toml

%prep
%oreon_sha256
%autosetup -n coverage-%{version}

%generate_buildrequires
%pyproject_buildrequires -x toml

%build
%pyproject_wheel

%install
%pyproject_install
%oreon_py_save_files coverage

%check
PYTHONPATH=%{buildroot}%{python3_sitearch}:%{buildroot}%{python3_sitelib} python3 -c 'import coverage'

%files -n python3-coverage -f %oreon_py_files
%doc CHANGES.rst README.rst news

%changelog
%autochangelog
