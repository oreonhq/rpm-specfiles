# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1e740886083ff95530d694e6a3f09ed914bcf92a496d16acd307c6c3484fc36d
%global source1_hash 368ddcd8dd0038f763321acde66a47ecf9ba0a523a88251707939bcc95c9951d
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global srcname pydantic-core
%global pypi_name pydantic_core

Name:           python-%{srcname}
Version:        2.50.5
Release:        1%{?dist}
Summary:        Core functionality for Pydantic validation and serialization
License:        MIT AND Unicode-3.0 AND Zlib AND Unlicense AND Apache-2.0 AND BSD-2-Clause AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT)
URL:            https://github.com/pydantic/pydantic-core
Source0:        https://files.pythonhosted.org/packages/source/p/pydantic-core/%{pypi_name}-%{version}.tar.gz
Source1:        %{pypi_name}-%{version}-vendor.tar.xz

%description
Core functionality for Pydantic validation and serialization.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  cargo
BuildRequires:  python3-devel
BuildRequires:  python3-maturin
BuildRequires:  python3-typing-extensions

%description -n python3-%{srcname}
Core functionality for Pydantic validation and serialization.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -n %{pypi_name}-%{version}
tar -xf %{SOURCE1}
mkdir -p .cargo
cat > .cargo/config.toml << 'EOF'
[net]
offline = true

[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF

%generate_buildrequires
%pyproject_buildrequires

%build
export CARGO_NET_OFFLINE=true
export RUSTFLAGS="%build_rustflags"
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l pydantic_core

%files -n python3-%{srcname} -f %{pyproject_files}
%doc README.md

%changelog
%autochangelog
