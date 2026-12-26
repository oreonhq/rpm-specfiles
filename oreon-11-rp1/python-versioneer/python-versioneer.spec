# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 697506f246140c80859e5ea4b1433fd80eff649a806e7cfc853f64fb3fc056a8
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-versioneer
Version:        0.30
Release:        1%{?dist}
Summary:        Version-string manager for setuptools projects
License:        Unlicense
URL:            https://github.com/python-versioneer/python-versioneer
Source0:        %{pypi_source versioneer}
BuildArch:      noarch

%description
Versioneer automatically updates version strings by asking the version-control
system about the current tree.

%package -n python3-versioneer
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-versioneer
Versioneer automatically updates version strings by asking the version-control
system about the current tree.

%pyproject_extras_subpkg -n python3-versioneer toml

%prep
%oreon_sha256
%autosetup -n versioneer-%{version}

%generate_buildrequires
%pyproject_buildrequires -x toml

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l versioneer

%check
%{python3} setup.py make_versioneer
%{python3} -m unittest discover test

%files -n python3-versioneer -f %{pyproject_files}
%doc README.md details.md
%{_bindir}/versioneer

%changelog
%autochangelog
