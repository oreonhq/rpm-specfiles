# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash d9883f1b8259e3bfc42565d0bc6fdc760012008552aa449f75efd2d48319b82b

Name: python3-decorator
Version: 5.3.2
Release: 1%{?dist}
Summary: Decorators for Python
License: BSD-2-Clause
URL: https://github.com/micheles/decorator
Source0: https://files.pythonhosted.org/packages/4e/a2/dc08c667e7e51cb035ffab38ae98d7d0f249092591130db4f67dc26b0021/decorator-5.3.2.tar.gz
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-setuptools

Requires: python3
Provides: python3dist(decorator) = %{version}

%description
Utilities for defining signature-preserving Python decorators.

%prep
%oreon_sha256
%autosetup -n decorator-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
PYTHONPATH=%{buildroot}%{python3_sitelib} python3 - <<'PY'
from decorator import decorator
@decorator
def passthrough(func, *args, **kwargs):
    return func(*args, **kwargs)
@passthrough
def add(left, right):
    return left + right
assert add(2, 3) == 5
PY

%files -f %{_builddir}/%{name}.files
%license LICENSE.txt

%changelog
%autochangelog
