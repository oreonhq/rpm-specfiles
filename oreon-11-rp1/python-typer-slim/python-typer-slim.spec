# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f0ed36127183f52ae6ced2ecb2521789995992c521a46083bfcdbb652d22ad34
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond check %{?with_bootstrap:0}%{!?with_bootstrap:1}

%global srcname typer-slim
%global pypi_name typer_slim

Name:           python-%{srcname}
Version:        0.24.0
Release:        1%{?dist}
Summary:        Typer, build great CLIs. Easy to code. Based on Python type hints
License:        MIT
URL:            https://github.com/fastapi/typer
Source0:        https://files.pythonhosted.org/packages/source/t/typer-slim/typer_slim-%{version}.tar.gz
BuildArch:      noarch

%description
Typer, build great CLIs. Easy to code. Based on Python type hints.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
%if %{with check}
BuildRequires:  python3-pytest
BuildRequires:  python3-pytest-cov
BuildRequires:  python3-pytest-xdist
BuildRequires:  python3-rich
BuildRequires:  python3-shellingham
%endif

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
export CI=true
export TERMINAL_WIDTH=3000
export _TYPER_FORCE_DISABLE_TERMINAL=1
export _TYPER_RUN_INSTALL_COMPLETION_TESTS=1
ignore="${ignore-} --ignore=tests/test_tutorial/test_subcommands/test_tutorial001.py"
ignore="${ignore-} --ignore=tests/test_tutorial/test_subcommands/test_tutorial003.py"
skiptests+="not test_binary_stderr"
%pytest -rs --no-cov ${ignore} -k "$skiptests"
%endif

%files -n python3-%{srcname} -f %{pyproject_files}

%changelog
%autochangelog
