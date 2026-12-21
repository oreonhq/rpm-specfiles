# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 221b65e1c2e48de9fd11bf7e8c165adaf91648f49a11f390d086a498386f2984
%global pypi_name python-dbusmock
%global srcname python_dbusmock

Name: python3-dbusmock
Version: 0.38.1
Release: 1%{?dist}
Summary: Mock D-Bus objects for tests
License: LGPL-3.0-or-later
URL: https://github.com/martinpitt/python-dbusmock
Source0: https://files.pythonhosted.org/packages/source/p/%{pypi_name}/%{srcname}-%{version}.tar.gz
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: python3
BuildRequires: python3-rpm-macros
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-setuptools
BuildRequires: python3-setuptools_scm
BuildRequires: python3-wheel
BuildRequires: python3-dbus
Requires: python3
Requires: python-dbus
Requires: python3-gobject
Provides: python3dist(dbusmock) = %{version}
Provides: python3dist(python-dbusmock) = %{version}

%description
python-dbusmock lets tests mock D-Bus services on a local bus.

%prep
%oreon_sha256
%autosetup -n %{srcname}-%{version} -p1

%build
export SETUPTOOLS_SCM_PRETEND_VERSION=%{version}
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
cd /
PYTHONPATH=%{buildroot}%{python3_sitelib} python3 -c 'import dbusmock'

%files -f %{_builddir}/%{name}.files

%changelog
%autochangelog
