# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash bfb70c49663f63b0440f2b54dbc6b0d1650e56dfe4e2641f59b2c6f727b44aca
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond check %{?with_bootstrap:0}%{!?with_bootstrap:1}

%global srcname cheroot
%global pypi_name cheroot

Name:           python-%{srcname}
Version:        11.1.2
Release:        1%{?dist}
Summary:        Highly-optimized, pure-python HTTP server
License:        BSD-3-Clause
URL:            https://cheroot.cherrypy.dev
Source0:        https://files.pythonhosted.org/packages/source/c/cheroot/cheroot-%{version}.tar.gz
BuildArch:      noarch

%description
Highly-optimized, pure-python HTTP server.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
%if %{with check}
BuildRequires:  python3-pytest
%endif

%description -n python3-%{srcname}
Highly-optimized, pure-python HTTP server.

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
