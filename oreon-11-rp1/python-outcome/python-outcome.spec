# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 9dcf02e65f2971b80047b377468e72a268e15c0af3cf1238e6ff14f7f91143b8
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-outcome
Version:        1.3.0.post0
Release:        %{autorelease}
Summary:        Capture the outcome of Python function calls
License:        MIT
URL:            https://github.com/python-trio/outcome
Source0:        %{pypi_source outcome}
BuildArch:      noarch

%global common_description %{expand:
Capture the outcome of Python function calls.
}

%description %{common_description}

%package -n python3-outcome
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-outcome %{common_description}

%prep
%oreon_sha256
%autosetup -n outcome-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l outcome

%check
%pyproject_check_import -t

%files -n python3-outcome -f %{pyproject_files}
%doc README.rst

%changelog
%autochangelog
