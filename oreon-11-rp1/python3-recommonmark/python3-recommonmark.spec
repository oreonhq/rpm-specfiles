# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash bdb4db649f2222dcd8d2d844f0006b958d627f732415d399791ee436a3686d67
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: python3-recommonmark
Version: 0.7.1
Release: 1%{?dist}
Summary: CommonMark bridge for docutils and Sphinx
License: MIT
URL: https://pypi.org/project/recommonmark/
Source0: https://files.pythonhosted.org/packages/1c/00/3dd2bdc4184b0ce754b5b446325abf45c2e0a347e022292ddc44670f628c/recommonmark-0.7.1.tar.gz
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-setuptools
BuildRequires: python3-wheel
BuildRequires: python3-commonmark
BuildRequires: python3-docutils
BuildRequires: python3-sphinx
Requires: python3
Requires: python3-commonmark
Requires: python3-docutils
Requires: python3-sphinx

%description
docutils and Sphinx bridge so CommonMark can be used in those tools.

%prep
%oreon_sha256
%autosetup -n recommonmark-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
python3 -c 'import recommonmark'

%files -f %{_builddir}/%{name}.files

%changelog
%autochangelog
