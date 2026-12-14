# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash aa9d40ab1f9e14bdb7d401f42210df35d017c9b97991baeb18568cedfb8c6489
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond check %{?with_bootstrap:0}%{!?with_bootstrap:1}

%global srcname portend
%global pypi_name portend

Name:           python-%{srcname}
Version:        3.2.1
Release:        1%{?dist}
Summary:        TCP port monitoring and discovery
License:        MIT
URL:            https://github.com/jaraco/portend
Source0:        https://files.pythonhosted.org/packages/source/p/portend/portend-%{version}.tar.gz
BuildArch:      noarch

%description
TCP port monitoring and discovery.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
%if %{with check}
BuildRequires:  python3-pytest
BuildRequires:  python3-tempora
%endif

%description -n python3-%{srcname}
TCP port monitoring and discovery.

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
