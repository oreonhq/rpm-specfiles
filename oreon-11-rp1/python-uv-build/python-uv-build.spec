# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7f67b18a83af209b66b1ec3d6ed565406dab2ebfee7bbe3598b541e7d39a5e5a
%global source1_hash 409a77c4f9e23caf8b36cc77aea40598055485e651180cdd495547d0f5c8ee68
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global srcname uv-build
%global pypi_name uv_build

Name:           python-%{srcname}
Version:        0.12.24
Release:        1%{?dist}
Summary:        The uv build backend
License:        (MIT OR Apache-2.0) AND MIT AND Apache-2.0 AND Unicode-3.0 AND Unlicense AND Zlib AND 0BSD AND BSD-2-Clause AND BSD-3-Clause AND BSL-1.0 AND CC0-1.0 AND MPL-2.0
URL:            https://github.com/astral-sh/uv
Source0:        https://files.pythonhosted.org/packages/source/u/uv-build/%{pypi_name}-%{version}.tar.gz
Source1:        %{pypi_name}-%{version}-vendor.tar.xz

%description
This package provides only the uv build backend, a cut down version of uv.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  cargo
BuildRequires:  python3-devel
BuildRequires:  python3-maturin

%description -n python3-%{srcname}
This package provides only the uv build backend, a cut down version of uv.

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
%pyproject_save_files -l uv_build

%files -n python3-%{srcname} -f %{pyproject_files}
%doc README.md

%changelog
%autochangelog
