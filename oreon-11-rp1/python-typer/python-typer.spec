# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 8189a53bb9684dc551e0b61e71904b323214884f2eb14bfe71aa859ae980d10a
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname typer
%global pypi_name typer

Name:           python-%{srcname}
Version:        0.29.3
Release:        1%{?dist}
Summary:        Typer, build great CLIs. Easy to code. Based on Python type hints
License:        MIT
URL:            https://github.com/fastapi/typer
Source0:        https://files.pythonhosted.org/packages/source/t/typer/typer-%{version}.tar.gz
BuildArch:      noarch

%description
Typer, build great CLIs. Easy to code. Based on Python type hints.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Typer, build great CLIs. Easy to code. Based on Python type hints.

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
%doc README.md

%changelog
%autochangelog
