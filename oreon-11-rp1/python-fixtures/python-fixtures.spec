# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b7db64014732513f23d12b0c49ae527ba0c0c1f2667ec97d9136d67157ebce5d
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-fixtures
Version:        4.3.2
Release:        %{autorelease}
Summary:        Fixtures, reusable state for writing clean tests and more
License:        MIT
URL:            https://github.com/testing-cabal/fixtures
Source0:        %{pypi_source fixtures}
BuildArch:      noarch

%global common_description %{expand:
Fixtures, reusable state for writing clean tests and more.
}

%description %{common_description}

%package -n python3-fixtures
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-fixtures %{common_description}

%prep
%oreon_sha256
%autosetup -n fixtures-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l fixtures

%check
%pyproject_check_import -t

%files -n python3-fixtures -f %{pyproject_files}
%doc NEWS README.rst

%changelog
%autochangelog
