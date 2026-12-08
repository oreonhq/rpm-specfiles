# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 97d99d041d71e3b1831b6713db74ea24ac6e5bfa18eb481598b81d624cad16d2
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-tox-current-env
Version:        0.0.17
Release:        %{autorelease}
Summary:        Use current environment instead of virtualenv for tox testenvs
License:        MIT
URL:            https://github.com/fedora-python/tox-current-env
Source0:        %{pypi_source tox_current_env}
BuildArch:      noarch

%global common_description %{expand:
Use current environment instead of virtualenv for tox testenvs.
}

%description %{common_description}

%package -n python3-tox-current-env
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-tox-current-env %{common_description}

%prep
%oreon_sha256
%autosetup -n tox_current_env-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l tox_current_env

%check
%pyproject_check_import -t

%files -n python3-tox-current-env -f %{pyproject_files}
%doc README.rst

%changelog
%autochangelog
