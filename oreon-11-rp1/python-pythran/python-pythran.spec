# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 18a096daa8b4bbe3ace06ce5d7325be5ff57aec4cf67b91834cf1b757b3e5392
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname pythran
%global pypi_name pythran

Name:           python-%{srcname}
Version:        0.19.0
Release:        1%{?dist}
Summary:        Ahead of Time compiler for numeric kernels
License:        BSD-3-Clause AND (MIT OR NCSA)
URL:            https://github.com/serge-sans-paille/pythran
Source0:        https://files.pythonhosted.org/packages/source/p/pythran/pythran-%{version}.tar.gz
BuildArch:      noarch

%description
Ahead of Time compiler for numeric kernels.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Ahead of Time compiler for numeric kernels.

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
%doc Changelog README.rst

%changelog
%autochangelog
