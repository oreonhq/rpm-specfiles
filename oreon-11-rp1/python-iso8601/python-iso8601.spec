# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6b1d3829ee8921c4301998c909f7829fa9ed3cbdac0d3b16af2d743aed1ba8df
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname iso8601

Name:           python-%{srcname}
Version:        2.1.0
Release:        1%{?dist}
Summary:        ISO 8601 parser for Python
License:        MIT
URL:            https://github.com/micktwomey/pyiso8601
Source0:        %{pypi_source iso8601}
BuildArch:      noarch

%description
This module parses the most common forms of ISO 8601 date strings
into datetime objects.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
This module parses the most common forms of ISO 8601 date strings
into datetime objects.

%prep
%oreon_sha256
%autosetup -n iso8601-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files %{srcname}

%if %{with check}
%check
%pytest
%endif

%files -n python3-%{srcname} -f %{pyproject_files}
%license LICENSE
%doc README.rst

%changelog
%autochangelog
