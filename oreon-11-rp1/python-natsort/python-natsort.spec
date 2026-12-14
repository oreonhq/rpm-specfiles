# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 45312c4a0e5507593da193dedd04abb1469253b601ecaf63445ad80f0a1ea581
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname natsort
%global pypi_name natsort

Name:           python-%{srcname}
Version:        8.4.0
Release:        1%{?dist}
Summary:        Simple yet flexible natural sorting in Python
License:        MIT
URL:            https://github.com/SethMMorton/natsort
Source0:        https://files.pythonhosted.org/packages/source/n/natsort/natsort-%{version}.tar.gz
BuildArch:      noarch

%description
Simple yet flexible natural sorting in Python.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Simple yet flexible natural sorting in Python.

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
%doc CHANGELOG.md README.rst

%changelog
%autochangelog
