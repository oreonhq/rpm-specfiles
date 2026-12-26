# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 754b07b62046ddd03925ee8b110155a9a55cca20c10c483583676527966c71e4
%global source1_hash 7ca4cf27e4e1f2debc28f6c7e1fedb0aaf6645af8517ce80a11e9f1d1e6602c6
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: breezy
Version: 3.3.26
Release: 1%{?dist}
Summary: Friendly distributed version control system
License: GPL-2.0-or-later
URL: https://pypi.org/project/breezy/
Source0: https://files.pythonhosted.org/packages/ab/12/9b9553863e02da1751fca5f84c151c202dc6f7380767c5cf62619313c3aa/breezy-3.3.26.tar.gz
Source1: https://tarballs.oreonhq.com/breezy-%{version}-vendor.tar.xz

BuildRequires: oreon-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-setuptools
BuildRequires: python3-cython
BuildRequires: python3-setuptools-rust
BuildRequires: python3-setuptools-gettext
BuildRequires: rust
BuildRequires: cargo
BuildRequires: gcc
BuildRequires: python3-catalogus
BuildRequires: python3-configobj
BuildRequires: python3-fastbencode
BuildRequires: python3-patiencediff
BuildRequires: python3-merge3
BuildRequires: python3-dulwich
BuildRequires: python3-urllib3
BuildRequires: python3-pyyaml
BuildRequires: python3-vcsgraph
Requires: python3
Requires: python3-catalogus
Requires: python3-configobj
Requires: python3-fastbencode
Requires: python3-patiencediff
Requires: python3-merge3
Requires: python3-dulwich
Requires: python3-urllib3
Requires: python3-pyyaml
Requires: python3-vcsgraph

%description
Friendly distributed version control system

%prep
%oreon_sha256
echo '%{source1_hash}  %{SOURCE1}' | sha256sum -c -
%autosetup -n breezy-%{version}
tar -xf %{SOURCE1}
%oreon_cargo_prep vendor

%build
export CARGO_HOME=%{_builddir}/cargo-home
mkdir -p "$CARGO_HOME"
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
ln -s brz %{buildroot}%{_bindir}/bzr
%oreon_filelist
sed -i '\|/bin/bzr$|d;\|/bin/brz$|d' %{_builddir}/%{name}.files

%check
python3 -c 'import breezy'

%files -f %{_builddir}/%{name}.files
%{_bindir}/brz
%{_bindir}/bzr

%changelog
%autochangelog
