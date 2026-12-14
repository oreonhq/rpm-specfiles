# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b3dffaebd884d8cd778494369603a9e7b58d29111bf6b41bdc2dcd87203af4e9
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname requests-oauthlib
%global pypi_name requests-oauthlib

Name:           python-%{srcname}
Version:        2.0.0
Release:        1%{?dist}
Summary:        OAuthlib authentication support for Requests
License:        ISC
URL:            https://github.com/requests/requests-oauthlib
Source0:        https://files.pythonhosted.org/packages/source/r/requests-oauthlib/requests-oauthlib-%{version}.tar.gz
BuildArch:      noarch

%description
OAuthlib authentication support for Requests.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
OAuthlib authentication support for Requests.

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
%doc HISTORY.rst README.rst

%changelog
%autochangelog
