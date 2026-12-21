# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9bbfada76703fd1d784b83eea012e3e8c6a001a876543ef104fa56aaaeb072b4
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-click
Version:        8.5.1
Release:        %{autorelease}
Summary:        Composable command line interface toolkit
License:        BSD-3-Clause
URL:            https://github.com/pallets/click/
Source0:        %{pypi_source click}
BuildArch:      noarch

%global common_description %{expand:
Composable command line interface toolkit.
}

%description %{common_description}

%package -n python3-click
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-click %{common_description}

%prep
%oreon_sha256
%autosetup -n click-%{version}
%pyproject_patch_dependency flit_core:drop_upper

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l click

%check
%pyproject_check_import -t

%files -n python3-click -f %{pyproject_files}
%doc CHANGES.md README.md

%changelog
%autochangelog
