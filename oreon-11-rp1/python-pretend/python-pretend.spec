# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash c90eb810cde8ebb06dafcb8796f9a95228ce796531bc806e794c2f4649aa1b10
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-pretend
Version:        1.0.9
Release:        %{autorelease}
Summary:        A library for stubbing in Python
License:        MIT
URL:            https://github.com/alex/pretend
Source0:        %{pypi_source pretend}
BuildArch:      noarch

%global common_description %{expand:
A library for stubbing in Python.
}

%description %{common_description}

%package -n python3-pretend
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-pretend %{common_description}

%prep
%oreon_sha256
%autosetup -n pretend-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l pretend

%check
%pyproject_check_import -t

%files -n python3-pretend -f %{pyproject_files}
%doc README.rst

%changelog
%autochangelog
