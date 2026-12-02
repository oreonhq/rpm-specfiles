# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4cf17c82fb9646d1bc9ca92ac280813a3b605d8c421225fd9913154103ee1fbd
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global pypi_name sphinx-copybutton
%global mod_name sphinx_copybutton

%global common_description %{expand:
A small sphinx extension to add a copy button to code blocks.}

Name:           python-%{pypi_name}
Version:        0.5.2
Release:        1%{?dist}
Summary:        Add a copy button to code blocks in Sphinx documentation
License:        MIT
URL:            https://github.com/executablebooks/sphinx-copybutton
Source0:        %{pypi_source %{pypi_name}}

BuildArch:      noarch

BuildRequires: oreon-rpm-macros
BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-sphinx

%description %{common_description}

%package -n python%{python3_pkgversion}-%{pypi_name}
Summary:        %{summary}

%description -n python%{python3_pkgversion}-%{pypi_name} %{common_description}

%prep
%oreon_sha256
%autosetup -p1 -n %{pypi_name}-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l %{mod_name}

%check
%pyproject_check_import

%files -n python%{python3_pkgversion}-%{pypi_name} -f %{pyproject_files}
%doc README.md

%changelog
%autochangelog
