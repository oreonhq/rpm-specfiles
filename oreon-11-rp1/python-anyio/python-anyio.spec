# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 59bb03251907983d1603d27c3087ddb1e93299ea2163adcdba37899a4fb12ffb
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-anyio
Version:        4.16.0
Release:        %{autorelease}
Summary:        High-level concurrency and networking framework on top of asyncio or Trio
License:        MIT
URL:            https://pypi.org/project/anyio/
Source0:        %{pypi_source anyio}
BuildArch:      noarch

%global common_description %{expand:
High-level concurrency and networking framework on top of asyncio or Trio.
}

%description %{common_description}

%package -n python3-anyio
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-anyio %{common_description}

%prep
%oreon_sha256
%autosetup -n anyio-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l anyio

%check
%pyproject_check_import -t

%files -n python3-anyio -f %{pyproject_files}
%doc README.rst

%changelog
%autochangelog
