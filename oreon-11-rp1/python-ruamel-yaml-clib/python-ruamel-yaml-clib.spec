# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 46e4cc8c43ef6a94885f72512094e482114a8a706d3c555a34ed4b0d20200600
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-ruamel-yaml-clib
Version:        0.2.15
Release:        %{autorelease}
Summary:        C based reader/scanner and emitter for ruamel.yaml
License:        MIT
URL:            https://sourceforge.net/projects/ruamel-yaml-clib/
Source0:        %{pypi_source ruamel_yaml_clib}

%global common_description %{expand:
C based reader/scanner and emitter for ruamel.yaml.
}

%description %{common_description}

%package -n python3-ruamel-yaml-clib
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel
BuildRequires:  clang
BuildRequires:  gcc

%description -n python3-ruamel-yaml-clib %{common_description}

%prep
%oreon_sha256
%autosetup -n ruamel.yaml.clib-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l _ruamel_yaml

%check
%pyproject_check_import

%files -n python3-ruamel-yaml-clib -f %{pyproject_files}
%doc README.md

%changelog
%autochangelog
