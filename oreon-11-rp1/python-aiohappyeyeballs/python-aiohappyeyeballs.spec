# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 065665c041c42a5938ed220bdcd7230f22527fbec085e1853d2402c8a3615d9d
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-aiohappyeyeballs
Version:        2.7.1
Release:        %{autorelease}
Summary:        Happy Eyeballs for asyncio
License:        MIT
URL:            https://pypi.org/project/aiohappyeyeballs/
Source0:        %{pypi_source aiohappyeyeballs}
BuildArch:      noarch

%global common_description %{expand:
Happy Eyeballs for asyncio.
}

%description %{common_description}

%package -n python3-aiohappyeyeballs
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-aiohappyeyeballs %{common_description}

%prep
%oreon_sha256
%autosetup -n aiohappyeyeballs-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l aiohappyeyeballs

%check
%pyproject_check_import -t

%files -n python3-aiohappyeyeballs -f %{pyproject_files}
%doc README.md

%changelog
%autochangelog
