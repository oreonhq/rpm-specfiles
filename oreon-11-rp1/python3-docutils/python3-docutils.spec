# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash fec9e0c783ddf63dd47727924e28382f5ba2ceae089eb68f150781cd8c4a8bee
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: python3-docutils
Version: 0.23.2
Release: 1%{?dist}
Summary: Docutils -- Python Documentation Utilities
License: BSD License
URL: https://pypi.org/project/docutils/
Source0: https://files.pythonhosted.org/packages/7b/23/ea3a45c92502f5ce03735e02bbd9ce2f140817a0768f728cfa7307f7acc5/docutils-0.23.2.tar.gz
Patch0001: 0001-build-with-flit_core-4.patch
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-flit-core
Requires: python3
Provides: /usr/bin/rst2man
Provides: python3dist(docutils) = %{version}
Provides: python3.15dist(docutils) = %{version}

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
