# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b521aaf09b3c46c7eabfb4208369aa27f5d8c8cf819b0b830427b78f53ac7d0e
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond check %{?with_bootstrap:0}%{!?with_bootstrap:1}

%global srcname cmd2
%global pypi_name cmd2

Name:           python-%{srcname}
Version:        4.4.5
Release:        1%{?dist}
Summary:        cmd2 - quickly build feature-rich and user-friendly interactive command line applications in Python
License:        MIT
URL:            https://github.com/python-cmd2/cmd2
Source0:        https://files.pythonhosted.org/packages/source/c/cmd2/cmd2-%{version}.tar.gz
BuildArch:      noarch

%description
cmd2 - quickly build feature-rich and user-friendly interactive command line applications in Python.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
%if %{with check}
BuildRequires:  python3-pytest
%endif

%description -n python3-%{srcname}
cmd2 - quickly build feature-rich and user-friendly interactive command line applications in Python.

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
%doc CHANGELOG.md README.md

%changelog
%autochangelog
