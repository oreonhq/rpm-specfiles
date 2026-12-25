# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           orbscli
Version:        1.0.6
Release:        1%{?dist}
Summary:        Oreon Build Service Command Line Interface
License:        GPL-3.0-or-later
URL:            https://github.com/oreonhq/orbscli
Source0:        https://tarballs.oreonhq.com/orbscli-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(wheel)
BuildRequires:  python3dist(click) >= 8.1
BuildRequires:  python3dist(httpx) >= 0.26
BuildRequires:  python3dist(packaging)
BuildRequires:  pyproject-rpm-macros

Requires:       python3-rpm
Requires:       python3dist(click) >= 8.1
Requires:       python3dist(httpx) >= 0.26
Requires:       python3dist(packaging)
Requires:       git
Requires:       patch
Requires:       rpmdevtools

%description
Interacts with Oreon Build Service and helps with maintenance.

%prep
%autosetup -n orbscli-%{version}
sed -i 's/^license = "GPL-3.0-or-later"/license = {text = "GPL-3.0-or-later"}/' pyproject.toml

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files orbscli policy plancmd planner specadd stackbump orespec scan repair chain_metadata cabal repoclosure

%check
%{python3} -c "import orbscli, policy, planner, specadd, plancmd"

%files -f %{pyproject_files}
%{_bindir}/orbscli

%changelog
%autochangelog
