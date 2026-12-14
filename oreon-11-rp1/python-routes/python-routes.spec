# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b6346459a15f0cbab01a45a90c3d25caf980d4733d628b4cc1952b865125d053
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname routes
%global pypi_name Routes

Name:           python-%{srcname}
Version:        2.5.1
Release:        1%{?dist}
Summary:        Routing Recognition and Generation Tools
License:        MIT
URL:            https://routes.readthedocs.io/
Source0:        https://files.pythonhosted.org/packages/source/r/Routes/Routes-%{version}.tar.gz
BuildArch:      noarch

%description
Routing Recognition and Generation Tools.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Routing Recognition and Generation Tools.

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
