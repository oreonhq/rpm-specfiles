# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 244035963e4428530d9e3a6101a1ef97209c6825edab1567beac148ccc1db1b6
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname pyperclip
%global pypi_name pyperclip

Name:           python-%{srcname}
Version:        1.11.0
Release:        1%{?dist}
Summary:        A cross-platform clipboard module for Python. (Only handles plain text for now.)
License:        BSD-3-Clause
URL:            https://github.com/asweigart/pyperclip
Source0:        https://files.pythonhosted.org/packages/source/p/pyperclip/pyperclip-%{version}.tar.gz
BuildArch:      noarch

%description
A cross-platform clipboard module for Python. (Only handles plain text for now.).

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
A cross-platform clipboard module for Python. (Only handles plain text for now.).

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
