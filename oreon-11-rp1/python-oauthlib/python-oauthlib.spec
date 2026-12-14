# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3d73febdb6faa00f277c81fb04be7b7586fb96fc3b7f0b9c772dada69a25ede7
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname oauthlib
%global pypi_name oauthlib

Name:           python-%{srcname}
Version:        4.0.1
Release:        1%{?dist}
Summary:        A generic, spec-compliant, thorough implementation of the OAuth request-signing logic
License:        BSD-3-Clause
URL:            https://github.com/oauthlib/oauthlib
Source0:        https://files.pythonhosted.org/packages/source/o/oauthlib/oauthlib-%{version}.tar.gz
BuildArch:      noarch

%description
A generic, spec-compliant, thorough implementation of the OAuth request-signing logic.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
A generic, spec-compliant, thorough implementation of the OAuth request-signing logic.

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
%doc CHANGELOG.rst README.rst

%changelog
%autochangelog
