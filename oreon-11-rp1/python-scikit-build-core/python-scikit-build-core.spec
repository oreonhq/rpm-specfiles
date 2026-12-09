# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7893709119c5ab1be75cd10442383132c9433b9f104dacef5185949efbea7974
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname scikit_build_core
%global pypi_name scikit_build_core

Name:           python-scikit-build-core
Version:        1.1.2
Release:        1%{?dist}
Summary:        Build backend for CMake based projects
License:        Apache-2.0
URL:            https://github.com/scikit-build/scikit-build-core
Source0:        %{pypi_source scikit_build_core}
BuildArch:      noarch

%description
A build backend for CMake-based Python projects.

%package -n python3-scikit-build-core
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros >= 1-31
BuildRequires:  python3-devel

%description -n python3-scikit-build-core
A build backend for CMake-based Python projects.

%prep
%oreon_sha256
%autosetup -n scikit_build_core-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%oreon_py_save_files scikit_build_core

%if %{with check}
%check
%pytest
%endif

%files -n python3-scikit-build-core -f %oreon_py_files
%doc README.md

%changelog
%autochangelog
