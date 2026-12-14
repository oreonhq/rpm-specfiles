# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d55e313d66717a697d940f55adf5eeef7d740b4b7d177fe004212ee98e337bef
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond check %{?with_bootstrap:0}%{!?with_bootstrap:1}

%global srcname asyncssh
%global pypi_name asyncssh

Name:           python-%{srcname}
Version:        2.24.2
Release:        1%{?dist}
Summary:        AsyncSSH: Asynchronous SSHv2 client and server library
License:        EPL-2.0 OR GPL-2.0-or-later
URL:            https://asyncssh.readthedocs.io/
Source0:        https://files.pythonhosted.org/packages/source/a/asyncssh/asyncssh-%{version}.tar.gz
BuildArch:      noarch

%description
AsyncSSH: Asynchronous SSHv2 client and server library.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
%if %{with check}
BuildRequires:  python3-pytest
%endif

%description -n python3-%{srcname}
AsyncSSH: Asynchronous SSHv2 client and server library.

%prep
%oreon_sha256
%autosetup -n %{pypi_name}-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l '*' +auto

%if %{with check}
%check
%pytest
%endif

%files -n python3-%{srcname} -f %{pyproject_files}
%doc README.rst

%changelog
%autochangelog
