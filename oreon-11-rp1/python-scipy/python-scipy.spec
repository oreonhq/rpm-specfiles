# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 52c4b7422442aba924d03ad4019852b08a92e64ea187b933135687bfe2747307
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap
%bcond check %{?with_bootstrap:0}%{!?with_bootstrap:1}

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
%if %{with check}
BuildRequires:  python3-pytest
BuildRequires:  python3-hypothesis
BuildRequires:  python3-pytest-xdist
%endif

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

%if %{with check}
%check
export CI=true
export PYTHONPATH=%{buildroot}%{python3_sitearch}:%{python3_sitearch}:%{python3_sitelib}
skiptest="(TestDatasets)"
skiptest+=" or (TestLinprogIPSpecific and test_solver_select)"
skiptest+=" or test_gh12922"
skiptest+=" or (TestPeriodogram and test_nd_axis_m1)"
skiptest+=" or (TestPeriodogram and test_nd_axis_0)"
skiptest+=" or (TestPdist and test_pdist_jensenshannon_iris)"
skiptest+=" or (test_rotation and test_align_vectors_single_vector)"
skiptest+=" or (test_lobpcg and test_tolerance_float32)"
skiptest+=" or (test_iterative and test_maxiter_worsening)"
skiptest+=" or (test_resampling and test_bootstrap_alternative)"
skiptest+=" or (TestNoData and test_nodata)"
skiptest+=" or (TestBSR and test_scalar_idx_dtype)"
skiptest+=" or (test_cont_basic and 500-200-ncf-arg74)"
skiptest+=" or (test_lobpcg and test_failure_to_run_iterations)"
skiptest+=" or test_data"
skiptest+=" or (test_all_data_read_overlap and test_all_data_read_bad_checksum)"
pushd %{buildroot}%{python3_sitearch}
pytest -v --ignore="scipy/datasets/tests/test_data.py" --ignore="scipy/stats/tests/test_continuous.py" \
  --ignore="scipy/io/matlab/tests/test_streams.py" -k "not $skiptest" scipy/ --numprocesses=auto
rm -rf gram{A,B}
rm -rf .pytest_cache
popd
%endif

%files -n python3-%{srcname} -f %{pyproject_files}
%doc README.rst

%changelog
%autochangelog
