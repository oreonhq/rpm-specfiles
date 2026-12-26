# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e7e1c1b6fe6495051c41c44fc50980ba37f8d874deb94ea680528b1a0442ff1a
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: python-progressbar2
Version: 4.7.1
Release: 1%{?dist}
Summary: Library to provide visual progress to long running operations
License: BSD-3-Clause
URL: https://github.com/WoLpH/python-progressbar
Source0: https://files.pythonhosted.org/packages/d4/cb/6c2cb8c9652fdfe1bd15ae723e5e97a77316daf9b3c6835b8b35ef07ece4/progressbar2-4.7.1.tar.gz
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-setuptools
BuildRequires: python3-setuptools_scm
BuildRequires: python3-utils

%description
A text progress bar is typically used to display the progress of a long running
operation, providing a visual cue that processing is underway.

%package -n python3-progressbar2
Summary: Library to provide visual progress to long running operations
Requires: python3
Requires: python3-utils
Provides: python3-progressbar = %{version}-%{release}

%description -n python3-progressbar2
A text progress bar is typically used to display the progress of a long running
operation, providing a visual cue that processing is underway.

%prep
%oreon_sha256
%autosetup -n progressbar2-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
PYTHONPATH=%{buildroot}%{python3_sitelib} python3 -c 'import progressbar'

%files -n python3-progressbar2 -f %{_builddir}/%{name}.files

%changelog
%autochangelog
