# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 194d693e0c1ac49e83c26455bdeeb2483235e6280313c58b11d0b71c19f58ed1
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: python3-commonmark
Version: 0.9.2
Release: 1%{?dist}
Summary: Python parser for the CommonMark Markdown spec
License: BSD-3-Clause
URL: https://pypi.org/project/commonmark/
Source0: https://files.pythonhosted.org/packages/3e/e4/0800832e530c88a8f80cb9e486879ea74257062dfe03a38c1ad535c2860e/commonmark-0.9.2.tar.gz
BuildArch: noarch

BuildRequires: oreon-rpm-macros >= 1-32
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-setuptools
BuildRequires: python3-wheel
Requires: python3

%description
Python parser for the CommonMark Markdown specification.

%prep
%oreon_sha256
%autosetup -n commonmark-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
PYTHONPATH=. python3 commonmark/tests/run_spec_tests.py

%files -f %{_builddir}/%{name}.files

%changelog
%autochangelog
