# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 393f0d516af101304390da79f702e2a4e03da50d0b0c5bacdb17e81ddc816148
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%bcond tests 0

Name:           python-fasteners
Version:        0.20
Release:        %{autorelease}
Summary:        A python package that provides useful locks

License:        Apache-2.0
URL:            https://github.com/harlowja/fasteners
Source0:        %{url}/archive/%{version}/fasteners-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  clang
BuildRequires:  gcc
BuildRequires:  python3-devel

%global common_description %{expand:
Cross platform locks for threads and processes}

%description %{common_description}

%package -n python3-fasteners
Summary:        A python package that provides useful locks

%description -n python3-fasteners %{common_description}

%prep
%oreon_sha256
%autosetup -p1 -n fasteners-%{version}
%pyproject_patch_dependency eventlet:ignore

%generate_buildrequires
%pyproject_buildrequires %{?with_tests:-g test}

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l fasteners

%check
%pyproject_check_import -e 'fasteners.pywin32*'
%pyproject_verify_license

%if %{with tests}
%pytest --ignore=tests/test_eventlet.py -rs --verbose
%endif

%files -n python3-fasteners -f %{pyproject_files}
%doc CHANGELOG.md
%doc README.md

%changelog
%autochangelog
