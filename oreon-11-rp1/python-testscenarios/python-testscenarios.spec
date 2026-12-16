# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash da185ee316d877021beb6395f2d80ced22a99c2876c42d54994e3bad3c3daf4d
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-testscenarios
Version:        0.7.0
Release:        %{autorelease}
Summary:        Testscenarios, a unittest extension for dependency injection
License:        MIT
URL:            https://github.com/testing-cabal/testscenarios
Source0:        %{pypi_source testscenarios}
BuildArch:      noarch

%global common_description %{expand:
Testscenarios, a unittest extension for dependency injection.
}

%description %{common_description}

%package -n python3-testscenarios
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel
BuildRequires: python3-testtools

%description -n python3-testscenarios %{common_description}

%prep
%oreon_sha256
%autosetup -n testscenarios-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l testscenarios

%check
%pyproject_check_import -t

%files -n python3-testscenarios -f %{pyproject_files}
%doc NEWS README.rst

%changelog
%autochangelog
