# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 0f1df037abb0683609242c621e9d9fcfe9dd65d96f52e4c2db473c90788a44cb
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: python-utils
Version: 5.0.0
Release: 1%{?dist}
Summary: Python Utils is a module with some convenient utilities
License: BSD-3-Clause
URL: https://github.com/WoLpH/python-utils
Source0: https://files.pythonhosted.org/packages/43/6a/03b5f84bdd43127e03156c3c3938915e25730df83bb77ed75f594c4df1c5/python_utils-5.0.0.tar.gz
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-uv-build
BuildRequires: python3-typing-extensions

%description
Python Utils is a collection of small Python functions and classes which
make common patterns shorter and easier. This module makes it easy to
execute common tasks in Python scripts such as converting text to numbers
and making sure a string is in unicode or bytes format.

%package -n python3-utils
Summary: Python Utils is a module with some convenient utilities
Requires: python3
Requires: python3-typing-extensions

%description -n python3-utils
Python Utils is a collection of small Python functions and classes which
make common patterns shorter and easier. This module makes it easy to
execute common tasks in Python scripts such as converting text to numbers
and making sure a string is in unicode or bytes format.

%prep
%oreon_sha256
%autosetup -n python_utils-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
PYTHONPATH=%{buildroot}%{python3_sitelib} python3 -c 'import python_utils'

%files -n python3-utils -f %{_builddir}/%{name}.files

%changelog
%autochangelog
