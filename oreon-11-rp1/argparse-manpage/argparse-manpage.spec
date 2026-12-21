# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d55ce1c246479ddd82871170a8cc543a6831bb68c87a298e47f0663a9330b74f
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           argparse-manpage
Version:        4.8
Release:        1%{?dist}
Summary:        Build manual page from Python's ArgumentParser object
License:        Apache-2.0
URL:            https://github.com/praiskup/argparse-manpage
Source0:        https://files.pythonhosted.org/packages/93/1d/7cad52af343d6445fdfff5dfc603259ea4404f9cd55e30f2d0699a3b2836/argparse_manpage-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
BuildRequires:  python3-build
BuildRequires:  python3-installer
BuildRequires:  python3-setuptools
BuildRequires:  python3-packaging
Requires:       python3
Provides:       python3-argparse-manpage = %{version}-%{release}
Provides:       python3dist(argparse-manpage) = %{version}
Provides:       python3.15dist(argparse-manpage) = %{version}

%description
Build manual page from Python's ArgumentParser object.

%prep
%oreon_sha256
%autosetup -n argparse_manpage-%{version}
rm -rf argparse_manpage.egg-info

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
export PYTHONPATH=%{buildroot}%{python3_sitelib}
python3 -c 'import argparse_manpage, build_manpages'

%oreon_files
%license LICENSE
%doc README.md

%changelog
%autochangelog
