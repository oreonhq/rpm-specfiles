# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 5558a7f5a05af9ecf744af91e5baefc436f93c9333e656c27ec253f9a6bbe178
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-aiohttp
Version:        3.14.5
Release:        %{autorelease}
Summary:        Async http client/server framework (asyncio)
License:        Apache-2.0 AND MIT
URL:            https://github.com/aio-libs/aiohttp
Source0:        %{pypi_source aiohttp}

%global common_description %{expand:
Async http client/server framework (asyncio).
}

%description %{common_description}

%package -n python3-aiohttp
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel
BuildRequires:  clang
BuildRequires:  gcc
Provides:       bundled(llhttp)

%description -n python3-aiohttp %{common_description}

%prep
%oreon_sha256
%autosetup -n aiohttp-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l aiohttp

%check
%pyproject_check_import -t

%files -n python3-aiohttp -f %{pyproject_files}
%doc CHANGES.rst README.rst

%changelog
%autochangelog
