# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 64f35fc503ac0e51310e0be9f4336533d26e375f343fda39da72c62d4b9ddb6e
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

Name:           python-testtools
Version:        2.9.2
Release:        1%{?dist}
Summary:        Extensions to the Python standard library unit testing framework
License:        MIT
URL:            https://github.com/testing-cabal/testtools
Source0:        %{pypi_source testtools}
BuildArch:      noarch

%description
Extensions to the Python standard library unit testing framework.

%package -n python3-testtools
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-testtools
Extensions to the Python standard library unit testing framework.

%prep
%oreon_sha256
%autosetup -n testtools-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files testtools

%if %{with check}
%check
%pytest
%endif

%files -n python3-testtools -f %{pyproject_files}
%license LICENSE
%doc doc/overview.rst

%changelog
%autochangelog
