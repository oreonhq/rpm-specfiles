# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6661e3dc1434d78781ccf7913442d90361dab395c3424efadb63bbb6ddea7ea3
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%global debug_package %{nil}

Name:           python-nanobind
Version:        3.1.0
Release:        1%{?dist}
Summary:        Tiny and efficient C++/Python bindings
License:        BSD-3-Clause AND MIT
URL:            https://nanobind.readthedocs.org/
Source0:        https://files.pythonhosted.org/packages/c7/1f/e28fae715401e8f57400e72aeaff4fde12046d31828164f34f61f0816da8/nanobind-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  cmake
BuildRequires:  ninja-build
BuildRequires:  python3-devel
BuildRequires:  python3-build
BuildRequires:  python3-installer
BuildRequires:  python3-scikit-build-core

%description
nanobind is a small binding library that exposes C++ types in Python and vice
versa.

%package -n python3-nanobind
Summary:        %{summary}
Requires:       python3
Provides:       python3dist(nanobind) = %{version}
Provides:       python3-nanobind-devel = %{version}-%{release}
Provides:       bundled(robin-map)

%description -n python3-nanobind
nanobind is a small binding library that exposes C++ types in Python and vice
versa.

%prep
%oreon_sha256
%autosetup -n nanobind-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
PYTHONPATH=%{buildroot}%{python3_sitelib} python3 -c 'import nanobind'

%files -n python3-nanobind -f %{_builddir}/%{name}.files
%license LICENSE ext/robin_map/LICENSE

%changelog
%autochangelog
