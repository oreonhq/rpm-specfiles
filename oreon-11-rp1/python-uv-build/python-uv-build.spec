# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 7dde1268624cdb440aee5c56b601527db31c85eb5b8fd58de68fa80d75121c61
%global source1_hash d68e52aa889042ccc1d8869d2abcecd2a62cfec07611e8d7e373729dc82cdf6b
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: python-uv-build
Version: 0.14.0
Release: 1%{?dist}
Summary: The uv build backend
License: MIT OR Apache-2.0
URL: https://pypi.org/project/uv-build/
Source0: https://files.pythonhosted.org/packages/d5/11/0b7578c100f50d0879c76695d8a5df481f74cb46b11862bfed564c49c8ec/uv_build-0.14.0.tar.gz
Source1: uv_build-0.14.0-vendor.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-maturin
BuildRequires: rust
BuildRequires: cargo
BuildRequires: gcc

%description
The uv build backend.

%package -n python3-uv-build
Summary: The uv build backend
Requires: python3

%description -n python3-uv-build
The uv build backend.

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -n uv_build-%{version}
tar -xf %{SOURCE1}
%oreon_cargo_prep vendor

%build
export CARGO_HOME=%{_builddir}/cargo-home
mkdir -p "$CARGO_HOME"
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
PYTHONPATH=%{buildroot}%{python3_sitearch}:%{buildroot}%{python3_sitelib} python3 -c 'import uv_build'

%files -n python3-uv-build -f %{_builddir}/%{name}.files

%changelog
%autochangelog
