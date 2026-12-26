# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6358c52882c96e66ac4a55eb3a72c7dd4a70763f8cc6fa4e70abde2656f4bf3b
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond tests 1
%bcond docs 0

Name:           python-service-identity
Version:        26.1.0
Release:        %{autorelease}
Summary:        Service identity verification for pyOpenSSL & cryptography
License:        MIT
URL:            https://github.com/pyca/service-identity
Source0:        %{pypi_source service_identity}
Patch:          0001-Remove-coverage-toml-test-dependency.patch
Patch:          0002-Remove-hatch-fancy-pypi-readme-build-system-dependency.patch

BuildArch:      noarch
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%global common_description %{expand:
Use this package if you want to verify that a PyCA cryptography certificate is
valid for a certain hostname or IP address, or if you use pyOpenSSL and don’t
want to be MITMed, or if you want to inspect certificates from either for
service IDs.  service-identity aspires to give you all the tools you need for
verifying whether a certificate is valid for the intended purposes.  In the
simplest case, this means host name verification.  However, service-identity
implements RFC 6125 fully.}

%description %{common_description}

%package -n     python3-service-identity
Summary:        %{summary}

%description -n python3-service-identity %{common_description}

%if %{with docs}
%package doc
Summary:        Documentation for %{name}

%description doc
%{common_description}

This is the documentation package for %{name}.
%endif

%pyproject_extras_subpkg -n python3-service-identity idna

%prep
%oreon_sha256
%autosetup -p1 -n service_identity-%{version}

%generate_buildrequires
%pyproject_buildrequires %{?with_tests:-g tests -x idna} %{?with_docs:-g docs}

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l service_identity

%if %{with docs}
PYTHONPATH=%{buildroot}%{python3_sitelib} sphinx-build docs html
rm -rf html/.{doctrees,buildinfo}
%endif

%check
%if %{with tests}
%pytest -v
%else
%pyproject_check_import
%endif

%files -n python3-service-identity -f %{pyproject_files}
%doc README.md

%if %{with docs}
%files doc
%doc html
%license LICENSE
%endif

%changelog
%autochangelog
