# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2af663381d5f8846b05b05b375ec6f86f6d483990f4b902e95cf287ed86a8e77
%global source1_hash 65adccd6c878b9a2acc43efe4eb8c96577a7e57e1aecce31d280540c9a1d884e
%global source2_hash 42bd11e1fdad1d2b9f3bb08f62eef51c158478b4a511940bf080ffa9b4b945eb
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global modname bcrypt
%global sum     Modern password hashing for your software and your servers

Name:               python-bcrypt
Version:            5.1.0
Release:        %{autorelease}
Summary:            %{sum}

License:            Apache-2.0 AND LicenseRef-Oreon-Public-Domain
URL:                https://pypi.python.org/pypi/bcrypt
Source0:            %pypi_source bcrypt
Source1:            https://tarballs.oreonhq.com/bcrypt-%{version}-vendor.tar.xz
Source2:            bcrypt-%{version}-Cargo.lock


%description
%{sum}.

%package -n python3-%{modname}
Summary:            %{sum}
License:            %{shrink:
    Apache-2.0 AND LicenseRef-Oreon-Public-Domain AND
    BSD-3-Clause AND
    MIT AND
    (Apache-2.0 OR MIT) AND
    (Unlicense OR MIT)
    }
BuildRequires: oreon-rpm-macros
BuildRequires: python3-setuptools >= 84.2.1-3
BuildRequires: python3-setuptools-rust
BuildRequires: clang
BuildRequires:      cargo-rpm-macros

%description -n python3-%{modname}
%{sum}.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
echo '%{source2_hash}  %{SOURCE2}' | sha256sum -c -
%autosetup -n %{modname}-%{version} -p1
cp -f %{SOURCE2} src/_bcrypt/Cargo.lock
tar -C src/_bcrypt -xf %{SOURCE1}
mkdir -p .cargo src/_bcrypt/.cargo
cat > src/_bcrypt/.cargo/config.toml << 'EOF'
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF
cat > .cargo/config.toml << 'EOF'
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "src/_bcrypt/vendor"
EOF

%generate_buildrequires
%pyproject_buildrequires -x tests

%build
export RUSTFLAGS="%build_rustflags --cfg pyo3_unsafe_allow_subinterpreters"
export CARGO_NET_OFFLINE=true
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l bcrypt

%check
%pytest

%files -n python3-%{modname} -f %{pyproject_files}
%doc README.rst

%changelog
%autochangelog
