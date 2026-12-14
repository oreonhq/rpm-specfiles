# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e69db5781da26e02a7b626538ca35738036431239ca29b45ce7c37a9bdc2c219
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname scikit-learn
%global pypi_name scikit_learn

Name:           python-%{srcname}
Version:        1.10.0
Release:        1%{?dist}
Summary:        A set of python modules for machine learning and data mining
License:        BSD-3-Clause
URL:            https://scikit-learn.org/
Source0:        https://files.pythonhosted.org/packages/source/s/scikit-learn/scikit_learn-%{version}.tar.gz

%description
A set of python modules for machine learning and data mining.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  python3-devel

%description -n python3-%{srcname}
A set of python modules for machine learning and data mining.

%prep
%oreon_sha256
%autosetup -n %{pypi_name}-%{version}
%pyproject_patch_dependency cython:drop_upper

%generate_buildrequires
%pyproject_buildrequires

%build
export LDFLAGS="$LDFLAGS -lpython%{python3_version}"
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
