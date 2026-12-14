# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6c70e78ee11300e8b21c0767c542ae6b102a49cac5cfd4e3e313d7bb907c5891
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname cherrypy
%global pypi_name cherrypy

Name:           python-%{srcname}
Version:        18.10.0
Release:        1%{?dist}
Summary:        Object-Oriented HTTP framework
License:        BSD-3-Clause
URL:            https://www.cherrypy.dev
Source0:        https://files.pythonhosted.org/packages/source/c/CherryPy/cherrypy-%{version}.tar.gz
BuildArch:      noarch

%description
Object-Oriented HTTP framework.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Object-Oriented HTTP framework.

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
