# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 746f5060322511280a1e50eb76846ed6bf2342984b2ac04dc42caa1a8d78799e
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: python3-docutils
Version: 0.23
Release: 1%{?dist}
Summary: Docutils -- Python Documentation Utilities
License: BSD License
URL: https://pypi.org/project/docutils/
Source0: https://files.pythonhosted.org/packages/39/a4/5180d9afc57e8fca05601dd652bdff19604c218814037fe90ffc7625a50a/docutils-%{version}.tar.gz
Patch0001: 0001-build-with-flit_core-4.patch
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-flit-core
Requires: python3
Provides: /usr/bin/rst2man

%description
Docutils -- Python Documentation Utilities

%prep
%oreon_sha256
%autosetup -p1 -n docutils-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
python3 -c 'import docutils'

%files -f %{_builddir}/%{name}.files

%changelog
%autochangelog
