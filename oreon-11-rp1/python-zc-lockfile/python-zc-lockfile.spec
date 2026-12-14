# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 498f37d33a36d1b1534ea31a0fbe3b5d371c862baeb8805f467a6d39948011ef
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname zc-lockfile
%global pypi_name zc_lockfile

Name:           python-%{srcname}
Version:        4.1
Release:        1%{?dist}
Summary:        Basic inter-process locks
License:        ZPL-2.1
URL:            https://github.com/zopefoundation/zc.lockfile
Source0:        https://files.pythonhosted.org/packages/source/z/zc.lockfile/zc_lockfile-%{version}.tar.gz
BuildArch:      noarch

%description
Basic inter-process locks.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Basic inter-process locks.

%prep
%oreon_sha256
%autosetup -n %{pypi_name}-%{version}
%pyproject_patch_dependency setuptools:drop_upper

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
