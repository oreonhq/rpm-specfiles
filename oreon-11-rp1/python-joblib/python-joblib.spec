# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2ccc96785b12046c08fd6d55839c12857831b54a3c1673ffadd2f04bfc4eda03
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname joblib
%global pypi_name joblib

Name:           python-%{srcname}
Version:        1.6.0
Release:        1%{?dist}
Summary:        Lightweight pipelining with Python functions
License:        BSD-3-Clause
URL:            https://joblib.readthedocs.io
Source0:        https://files.pythonhosted.org/packages/source/j/joblib/joblib-%{version}.tar.gz
BuildArch:      noarch

%description
Lightweight pipelining with Python functions.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Lightweight pipelining with Python functions.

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
