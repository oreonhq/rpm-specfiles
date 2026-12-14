# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 81e9a03754137a1201d9b534ddd599cc0eb5983fe941bce238dc8a76e442bb94
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname jsonpatch
%global pypi_name jsonpatch

Name:           python-%{srcname}
Version:        1.48
Release:        1%{?dist}
Summary:        Apply JSON-Patches (RFC 6902)
License:        BSD-3-Clause
URL:            https://github.com/stefankoegl/python-json-patch
Source0:        https://files.pythonhosted.org/packages/source/j/jsonpatch/jsonpatch-%{version}.tar.gz
BuildArch:      noarch

%description
Apply JSON-Patches (RFC 6902).

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Apply JSON-Patches (RFC 6902).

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
%doc README.md

%changelog
%autochangelog
