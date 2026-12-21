# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash f47eecd9468083c2029cc99945502cb7708b082c232f9aca65da147157b251c7
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-aiosignal
Version:        1.4.0
Release:        %{autorelease}
Summary:        aiosignal: a list of registered asynchronous callbacks
License:        MIT
URL:            https://github.com/aio-libs/aiosignal
Source0:        %{pypi_source aiosignal}
BuildArch:      noarch

%global common_description %{expand:
aiosignal: a list of registered asynchronous callbacks.
}

%description %{common_description}

%package -n python3-aiosignal
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-aiosignal %{common_description}

%prep
%oreon_sha256
%autosetup -n aiosignal-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l aiosignal

%check
%pyproject_check_import -t

%files -n python3-aiosignal -f %{pyproject_files}
%doc CHANGES.rst README.rst

%changelog
%autochangelog
