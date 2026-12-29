# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash a075b2114163d74050edb00c8b693d8ef29090ec0c3766ae729283520c4eb777
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond_with check

Name: python3-sphinx_rtd_theme
Version: 3.1.1
Release: 1%{?dist}
Summary: Read the Docs theme for Sphinx
License: MIT
URL: https://pypi.org/project/sphinx-rtd-theme/
Source0: https://files.pythonhosted.org/packages/86/61/a26cca0071a03c114b2337fb84436a6b0369b71e4f3db06770fc9af94382/sphinx_rtd_theme-3.1.1.tar.gz
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-setuptools
BuildRequires: python3-sphinx
BuildRequires: python3-sphinxcontrib-serializinghtml
BuildRequires: python3-docutils
BuildRequires: python3-sphinxcontrib-jquery
Requires: python3
Requires: python3-sphinx
Requires: python3-docutils
Requires: python3-sphinxcontrib-jquery

%description
Read the Docs theme for Sphinx

%prep
%oreon_sha256
%autosetup -n sphinx_rtd_theme-3.1.1

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
%if %{with check}
python3 -c 'import sphinx_rtd_theme'
%endif

%files -f %{_builddir}/%{name}.files

%changelog
%autochangelog
