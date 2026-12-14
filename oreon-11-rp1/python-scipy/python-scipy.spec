# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 52c4b7422442aba924d03ad4019852b08a92e64ea187b933135687bfe2747307
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global srcname scipy

Name:           python-%{srcname}
Version:        1.18.1
Release:        1%{?dist}
Summary:        Scientific tools for Python
License:        BSD-3-Clause AND LGPL-2.0-or-later AND BSL-1.0
URL:            https://scipy.org
Source0:        https://files.pythonhosted.org/packages/source/s/scipy/scipy-%{version}.tar.gz

%description
SciPy is an open source library of scientific tools for Python. SciPy
supplements the popular numpy module, gathering a variety of high level
science and engineering modules together as a single package.

%package -n python3-%{srcname}
Summary:        %{summary}
BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  flang
BuildRequires:  python3-devel
BuildRequires:  pkgconfig(openblas)

%description -n python3-%{srcname}
SciPy is an open source library of scientific tools for Python. SciPy
supplements the popular numpy module, gathering a variety of high level
science and engineering modules together as a single package.

%prep
%oreon_sha256
%autosetup -n %{srcname}-%{version}
%pyproject_patch_dependency cython:drop_upper
%pyproject_patch_dependency meson-python:drop_upper

%generate_buildrequires
%pyproject_buildrequires

%build
export FC=flang
export LDFLAGS="$LDFLAGS -lpython%{python3_version}"
%pyproject_wheel \
  -C setup-args=-Dblas=openblas \
  -C setup-args=-Dlapack=openblas

%install
%pyproject_install
%pyproject_save_files -l '*' +auto

%files -n python3-%{srcname} -f %{pyproject_files}
%doc README.rst

%changelog
%autochangelog
