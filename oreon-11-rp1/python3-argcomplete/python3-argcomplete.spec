# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4a5c5e3fa695b75c0d8691c9240d9720c076f22590009f34f3ee5695f8bef138
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: python3-argcomplete
Version: 3.9.3
Release: 1%{?dist}
Summary: Bash tab completion for argparse
License: Apache-2.0
URL: https://github.com/kislyuk/argcomplete
Source0: https://files.pythonhosted.org/packages/source/a/argcomplete/argcomplete-%{version}.tar.gz
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: python3-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-hatchling
BuildRequires: python3-hatch-vcs
Requires: python3
Provides: python3dist(argcomplete) = %{version}
Provides: python3.15dist(argcomplete) = %{version}

%description
argcomplete provides easy, extensible command line tab completion of
arguments for Python scripts that use argparse, in bash and other shells.

%prep
%oreon_sha256
%autosetup -n argcomplete-%{version}

%build
export SETUPTOOLS_SCM_PRETEND_VERSION=%{version}
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
cd /
PYTHONPATH=%{buildroot}%{python3_sitelib} python3 -c 'import argcomplete'

%files -f %{_builddir}/%{name}.files

%changelog
%autochangelog
