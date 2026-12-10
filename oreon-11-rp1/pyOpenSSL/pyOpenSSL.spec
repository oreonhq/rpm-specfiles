# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 28dfcce0162b9211413e26dfbfdf1d24317fbeba18fc93c12400a1856b2a0bc7
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global         srcname     pyopenssl

Name:           pyOpenSSL
Version:        26.4.0
Release:        %{autorelease}
Summary:        Python wrapper module around the OpenSSL library
License:        Apache-2.0
URL:            https://pyopenssl.readthedocs.org/
Source0:        %{pypi_source %{srcname} %{version}}

Patch:          0001-Limit-list-of-elliptic-curves-tested-to-those-in-Fed.patch
Patch1:         pyopenssl-tls13-master-key.patch
Patch2:         pyopenssl-tls13-no-master-secret.patch

BuildArch:      noarch

BuildRequires: oreon-rpm-macros
BuildRequires:  openssl
BuildRequires:  python3-devel
BuildRequires:  python3-pytest >= 9.2.0-4
BuildRequires:  python3-packaging >= 26.3-4
BuildRequires:  python3-pytest-rerunfailures
BuildRequires:  python3-pretend

%global _description %{expand:
High-level wrapper around a subset of the OpenSSL library, includes among others
 * SSL.Connection objects, wrapping the methods of Python's portable
   sockets
 * Callbacks written in Python
 * Extensive error-handling mechanism, mirroring OpenSSL's error codes}

%description %{_description}

%package -n python3-pyOpenSSL
Summary: Python 3 wrapper module around the OpenSSL library
Obsoletes: pyOpenSSL < 19.0.0-5
Provides: pyOpenSSL = %{version}-%{release}

%description -n python3-pyOpenSSL %{_description}

%prep
%oreon_sha256
%autosetup -p1 -n %{srcname}-%{version}

%generate_buildrequires
%pyproject_buildrequires -x test

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files OpenSSL

%check
%pyproject_check_import
%pytest -k "not test_sign_verify_with_text" -k "not test_sign_verify"

%files -n python3-pyOpenSSL -f %{pyproject_files}
%license LICENSE
%doc README.rst CHANGELOG.rst

%changelog
%autochangelog
