# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash cbf08fd0af284dc69718b9b76a8e6203df624d70209ea511e4219d350c856f63
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond check %{?with_bootstrap:0}%{!?with_bootstrap:1}

%global srcname more-itertools
%global pypi_name more_itertools

Name:           python-%{srcname}
Version:        11.2.1
Release:        1%{?dist}
Summary:        More routines for operating on iterables, beyond itertools
License:        MIT
URL:            https://github.com/more-itertools/more-itertools
Source0:        https://files.pythonhosted.org/packages/source/m/more-itertools/more_itertools-%{version}.tar.gz
BuildArch:      noarch

%description
More routines for operating on iterables, beyond itertools.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
%if %{with check}
BuildRequires:  python3-pytest
%endif

%description -n python3-%{srcname}
More routines for operating on iterables, beyond itertools.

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
%doc README.rst

%changelog
%autochangelog
