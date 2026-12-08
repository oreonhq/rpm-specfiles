# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash b97d5d6327067ee6b9dfcbdf606ade9ade70991e19c162e808ea39e5fcf0f8d3
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-zope-event
Version:        6.2
Release:        %{autorelease}
Summary:        Very basic event publishing system
License:        ZPL-2.1
URL:            https://github.com/zopefoundation/zope.event
Source0:        %{pypi_source zope_event}
BuildArch:      noarch

%global common_description %{expand:
Very basic event publishing system.
}

%description %{common_description}

%package -n python3-zope-event
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-zope-event %{common_description}

%prep
%oreon_sha256
%autosetup -n zope_event-%{version}
%pyproject_patch_dependency setuptools:drop_upper

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l zope.event

%check
%pyproject_check_import -t

%files -n python3-zope-event -f %{pyproject_files}
%doc CHANGES.rst README.rst

%changelog
%autochangelog
