# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 880c577ec9720b3a052d5bc611fb9f2269b3d87902ef42440df443b88e443280
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond check %{?with_bootstrap:0}%{!?with_bootstrap:1}

%global srcname jaraco-functools
%global pypi_name jaraco_functools

Name:           python-%{srcname}
Version:        4.6.0
Release:        1%{?dist}
Summary:        Functools like those found in stdlib
License:        MIT
URL:            https://github.com/jaraco/jaraco.functools
Source0:        https://files.pythonhosted.org/packages/source/j/jaraco.functools/jaraco_functools-%{version}.tar.gz
BuildArch:      noarch

%description
Functools like those found in stdlib.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
%if %{with check}
BuildRequires:  python3-pytest
BuildRequires:  python3-more-itertools
%endif

%description -n python3-%{srcname}
Functools like those found in stdlib.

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
%pytest --deselect=test_functools.py
%endif

%files -n python3-%{srcname} -f %{pyproject_files}
%doc NEWS.rst README.rst

%changelog
%autochangelog
