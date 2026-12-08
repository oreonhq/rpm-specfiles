# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 0de47f3c1a96cbec15ae7a1607d5a142ec39e501728055434358c2f4cf0f21a9
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-zope-testing
Version:        6.2
Release:        %{autorelease}
Summary:        Zope testing helpers
License:        ZPL-2.1
URL:            https://github.com/zopefoundation/zope.testing
Source0:        %{pypi_source zope_testing}
BuildArch:      noarch

%global common_description %{expand:
Zope testing helpers.
}

%description %{common_description}

%package -n python3-zope-testing
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-zope-testing %{common_description}

%prep
%oreon_sha256
%autosetup -n zope_testing-%{version}
%pyproject_patch_dependency setuptools:drop_upper

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l zope.testing

%check
%pyproject_check_import -t

%files -n python3-zope-testing -f %{pyproject_files}
%doc CHANGES.rst README.rst

%changelog
%autochangelog
