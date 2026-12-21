# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4bca21a5a2515dabf985176be897a5b3b624626b4a9fcb648720b7c5fab71627
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: python3-genshi
Version: 0.7.12
Release: 1%{?dist}
Summary: Toolkit for stream-based generation of output for the web
License: BSD-3-Clause
URL: https://pypi.org/project/Genshi/
Source0: https://files.pythonhosted.org/packages/75/07/66dcb3df7b3995b692ada621ef3cb8cca98da74bd7a1f1758e8fa0fff706/genshi-0.7.12.tar.gz

BuildRequires: oreon-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-setuptools
BuildRequires: python3-wheel
BuildRequires: clang
Requires: python3
Provides: python3dist(genshi) = %{version}
Provides: python3.15dist(genshi) = %{version}

%description
Toolkit for stream-based generation of output for the web.

%prep
%oreon_sha256
%autosetup -n genshi-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
python3 -c 'import genshi'

%files -f %{_builddir}/%{name}.files

%changelog
%autochangelog
