# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f1a6c9d391e661cc5b8d39861ff077a7dc24dc23833ccee564b234b81c82dfe3
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond check %{?with_bootstrap:0}%{!?with_bootstrap:1}

%global srcname jaraco-context
%global pypi_name jaraco_context

Name:           python-%{srcname}
Version:        6.1.2
Release:        1%{?dist}
Summary:        Useful decorators and context managers
License:        MIT
URL:            https://github.com/jaraco/jaraco.context
Source0:        https://files.pythonhosted.org/packages/source/j/jaraco.context/jaraco_context-%{version}.tar.gz
BuildArch:      noarch

%description
Useful decorators and context managers.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
%if %{with check}
BuildRequires:  python3-pytest
BuildRequires:  python3-jaraco-functools
BuildRequires:  python3-portend
BuildRequires:  python3-tempora
%endif

%description -n python3-%{srcname}
Useful decorators and context managers.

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
%doc NEWS.rst README.rst

%changelog
%autochangelog
