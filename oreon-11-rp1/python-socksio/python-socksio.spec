# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f88beb3da5b5c38b9890469de67d0cb0f9d494b78b106ca1845f96c10b91c4ac
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-socksio
Version:        1.0.0
Release:        %{autorelease}
Summary:        Sans-I/O implementation of SOCKS4, SOCKS4A, and SOCKS5
License:        MIT
URL:            https://github.com/sethmlarson/socksio
Source0:        %{pypi_source socksio}
Patch0:         socksio-flit-project-metadata.patch
BuildArch:      noarch

%global common_description %{expand:
Sans-I/O implementation of SOCKS4, SOCKS4A, and SOCKS5.
}

%description %{common_description}

%package -n python3-socksio
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-socksio %{common_description}

%prep
%oreon_sha256
%autosetup -n socksio-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l socksio

%check
%pyproject_check_import -t

%files -n python3-socksio -f %{pyproject_files}
%doc CHANGELOG.md README.md

%changelog
%autochangelog
