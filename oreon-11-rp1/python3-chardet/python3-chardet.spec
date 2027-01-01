# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6151f924ce02ecd5309740338e8b20968dfdc275ddaa2aa7fc8541ef2c208935
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: python3-chardet
Version: 7.8.0
Release: 1%{?dist}
Summary: Universal character encoding detector
License: 0BSD
URL: https://pypi.org/project/chardet/
Source0: https://files.pythonhosted.org/packages/56/25/a608572652722e09ece8dcc078b86ecb4a6d21d5b6e8cec99c76ff5c38cf/chardet-7.8.0.tar.gz
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-hatchling
BuildRequires: python3-hatch-vcs
Requires: python3
Provides: python3dist(chardet) = %{version}
Provides: python3.15dist(chardet) = %{version}

%description
Universal character encoding detector.

%prep
%oreon_sha256
%autosetup -n chardet-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
PYTHONPATH=%{buildroot}%{python3_sitelib} python3 -c 'import chardet'

%files -f %{_builddir}/%{name}.files

%changelog
%autochangelog
