# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7efb295c78a0ecd1235c5759e620b5da564ca80d2efcb0055423588547248b96
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-trio
Version:        0.35.0
Release:        %{autorelease}
Summary:        A friendly Python library for async concurrency and I/O
License:        MIT OR Apache-2.0
URL:            https://github.com/python-trio/trio
Source0:        %{pypi_source trio}
BuildArch:      noarch

%global common_description %{expand:
A friendly Python library for async concurrency and I/O.
}

%description %{common_description}

%package -n python3-trio
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-trio %{common_description}

%prep
%oreon_sha256
%autosetup -n trio-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l trio

%check
%pyproject_check_import -t

%files -n python3-trio -f %{pyproject_files}
%doc README.rst

%changelog
%autochangelog
