# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash dab81970bad6f0ab53b20745f1b01da37926e4c0fcd425046aa45e0d8efa18ed
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond check %{?with_bootstrap:0}%{!?with_bootstrap:1}

%global srcname jaraco-collections
%global pypi_name jaraco_collections

Name:           python-%{srcname}
Version:        5.2.1
Release:        1%{?dist}
Summary:        Collection objects similar to those in stdlib by jaraco
License:        MIT
URL:            https://github.com/jaraco/jaraco.collections
Source0:        https://files.pythonhosted.org/packages/source/j/jaraco.collections/jaraco_collections-%{version}.tar.gz
BuildArch:      noarch

%description
Collection objects similar to those in stdlib by jaraco.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
%if %{with check}
BuildRequires:  python3-pytest
%endif

%description -n python3-%{srcname}
Collection objects similar to those in stdlib by jaraco.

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
%doc NEWS.rst README.rst

%changelog
%autochangelog
