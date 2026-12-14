# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 0fcb57545848be86992e128218fd96dd87a6769ffdb1a968dff79632b85604d0
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond_with check

%global srcname websocket-client
%global pypi_name websocket_client

Name:           python-%{srcname}
Version:        1.9.2
Release:        1%{?dist}
Summary:        WebSocket client for Python with low level API options
License:        Apache-2.0
URL:            https://github.com/websocket-client/websocket-client
Source0:        https://files.pythonhosted.org/packages/source/w/websocket-client/websocket_client-%{version}.tar.gz
BuildArch:      noarch

%description
WebSocket client for Python with low level API options.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-%{srcname}
WebSocket client for Python with low level API options.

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
%doc ChangeLog README.md

%changelog
%autochangelog
