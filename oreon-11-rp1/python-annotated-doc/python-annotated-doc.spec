# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 0a30ef8f5322a4173720ae6712dc9a5e58f5a19868f3f167b4b5778db066c2b5
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname annotated-doc
%global pypi_name annotated_doc

Name:           python-%{srcname}
Version:        0.0.7
Release:        1%{?dist}
Summary:        Document parameters, class attributes, return types, and variables inline, with Annotated
License:        MIT
URL:            https://github.com/fastapi/annotated-doc
Source0:        https://files.pythonhosted.org/packages/source/a/annotated-doc/annotated_doc-%{version}.tar.gz
BuildArch:      noarch

%description
Document parameters, class attributes, return types, and variables inline, with Annotated.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
Document parameters, class attributes, return types, and variables inline, with Annotated.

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
