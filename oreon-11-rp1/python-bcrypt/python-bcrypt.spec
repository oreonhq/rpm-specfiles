# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 3a3fd2204178b6d2adcf09cb4f6426ffef54762577a7c9b54c159008cb288c18
%global source1_hash 5143f416484363af5964c7dcee73863242a30a1dd4754bb7b968ec40f53dab93
%global source2_hash 3d6cf0405508b0f2687e02db7ef7f1c6f82ddaa5e0042b9f55a6b244d4c00766
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global modname bcrypt
%global sum     Modern password hashing for your software and your servers

Name:               python-bcrypt
Version:            4.3.0
Release:        %{autorelease}
Summary:            %{sum}

License:            Apache-2.0 AND LicenseRef-Oreon-Public-Domain
URL:                https://pypi.python.org/pypi/bcrypt
Source0:            %pypi_source bcrypt
Source1:            bcrypt-%{version}-vendor.tar.xz
Source2:            bcrypt-%{version}-Cargo.lock

Patch:          python-bcrypt-4.3.0-pyo3.patch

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
