# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4f259e80cdfb6b3fc18a7de51fd1ef9ec79652f25019bae68975ca2468a34df8
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-pyjwt
Version:        2.15.1
Release:        %{autorelease}
Summary:        JSON Web Token implementation in Python
License:        MIT
URL:            https://github.com/jpadilla/pyjwt
Source0:        %{pypi_source pyjwt}
BuildArch:      noarch

%global common_description %{expand:
JSON Web Token implementation in Python.
}

%description %{common_description}

%package -n python3-pyjwt
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-pyjwt %{common_description}

%prep
%oreon_sha256
%autosetup -n pyjwt-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l jwt

%check
%pyproject_check_import -t

%files -n python3-pyjwt -f %{pyproject_files}
%doc CHANGELOG.rst README.rst

%changelog
%autochangelog
