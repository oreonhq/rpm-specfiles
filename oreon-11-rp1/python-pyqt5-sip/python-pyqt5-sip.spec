# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b94f0c7cf8f6335adb90aab1981756c94e1250854dbcc209271ba8c058c4ddbb
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global pkg_name pyqt5-sip
%global pypi_name pyqt5_sip
%global _sip_api_major 12
%global _sip_api_minor 20
%global _sip_api %{_sip_api_major}.%{_sip_api_minor}

Name:           python-%{pkg_name}
Version:        12.20.1
Release:        1%{?dist}
Summary:        The sip module support for PyQt5
License:        BSD-2-Clause
URL:            https://github.com/Python-SIP/sip
Source0:        https://files.pythonhosted.org/packages/source/P/PyQt5_sip/pyqt5_sip-%{version}.tar.gz

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  python3-devel

%global _description %{expand:
The sip extension module provides support for the PyQt5 package.
}

%description %_description

%package -n python3-%{pkg_name}
Summary:        %{summary}
Provides:       python3-pyqt5-sip-api(%{_sip_api_major}) = %{_sip_api}
Provides:       python3-pyqt5-sip-api(%{_sip_api_major})%{?_isa} = %{_sip_api}

%description -n python3-%{pkg_name} %_description

%prep
%oreon_sha256
%autosetup -p1 -n %{pypi_name}-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l PyQt5

%files -n python3-%{pkg_name} -f %{pyproject_files}
%doc README

%changelog
%autochangelog
