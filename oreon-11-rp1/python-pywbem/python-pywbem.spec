# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b537ebe837c4fd6f227c75dd196175e105b95fae9adcf19f790457ba35753343
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname pywbem
%global pypi_name pywbem

Name:           python-%{srcname}
Version:        1.9.1
Release:        1%{?dist}
Summary:        pywbem - A WBEM client
License:        LGPL-2.1-or-later
URL:            https://pywbem.github.io/pywbem/
Source0:        https://files.pythonhosted.org/packages/source/p/pywbem/pywbem-%{version}.tar.gz
BuildArch:      noarch

%description
pywbem - A WBEM client.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
pywbem - A WBEM client.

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
%doc README.md README_PYPI.md

%changelog
%autochangelog
