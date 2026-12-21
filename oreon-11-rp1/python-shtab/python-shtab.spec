# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later
%global source0_hash 6e08308e8506a01c94aae409315c3267db9a070c479c911f0f8b3c4eb4ffaa4d
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-shtab
Version:        1.14.2
Release:        1%{?dist}
Summary:        Automagic shell tab completion for Python CLI applications
License:        MPL-2.0
URL:            https://github.com/tqdm/shtab
Source0:        https://files.pythonhosted.org/packages/71/00/7c5fad5dd716e8538865d10a82b56f877efc9005ab31afdb7a9b5b6ed04f/shtab-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
BuildRequires:  python3-build
BuildRequires:  python3-installer
BuildRequires:  python3-setuptools >= 77
BuildRequires:  python3-setuptools_scm

%description
Automagic shell tab completion for Python CLI applications.

%package -n python3-shtab
Summary:        Automagic shell tab completion for Python CLI applications
Provides:       python3dist(shtab) = %{version}

%description -n python3-shtab
Automagic shell tab completion for Python CLI applications.

%prep
%oreon_sha256
%autosetup -n shtab-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_autosplit \
  python3-shtab:%{_bindir} \
  python3-shtab:%{python3_sitelib}

%check
export PYTHONPATH=%{buildroot}%{python3_sitelib}
python3 -c 'import shtab'

%oreon_files -n python3-shtab
%license LICENCE
%doc README.rst

%changelog
%autochangelog
