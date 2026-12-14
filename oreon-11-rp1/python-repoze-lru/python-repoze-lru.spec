# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a252408cd93fe670c88d6665b96fe5d42e071dba2507a1f21a1e609ae4fa891a
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond check %{?with_bootstrap:0}%{!?with_bootstrap:1}

%global srcname repoze-lru
%global pypi_name repoze_lru

Name:           python-%{srcname}
Version:        0.8
Release:        1%{?dist}
Summary:        A tiny LRU cache implementation and decorator
License:        LicenseRef-Repoze-BSD-derived
URL:            https://github.com/repoze/repoze.lru/blob/master/CHANGES.rst
Source0:        https://files.pythonhosted.org/packages/source/r/repoze-lru/repoze_lru-%{version}.tar.gz
BuildArch:      noarch

%description
A tiny LRU cache implementation and decorator.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
%if %{with check}
BuildRequires:  python3-pytest
%endif

%description -n python3-%{srcname}
A tiny LRU cache implementation and decorator.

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
%doc CHANGES.rst README.rst

%changelog
%autochangelog
