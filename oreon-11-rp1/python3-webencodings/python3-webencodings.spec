# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 565f9ad031c702dae404e27a099e3e09186a3ab1b9520f06d215502b651fd910
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: python3-webencodings
Version: 0.6.1
Release: 1%{?dist}
Summary: Character encoding aliases for legacy web content
License: BSD-3-Clause
URL: https://pypi.org/project/webencodings/
Source0: https://files.pythonhosted.org/packages/d5/a0/8fd707bcb776a7be556bad06a2ea5fb9bd519df78ef8e26f70ccf0f38bff/webencodings-0.6.1.tar.gz
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3dist(flit-core)
Requires: python3
Provides: python3dist(webencodings) = %{version}
Provides: python3.15dist(webencodings) = %{version}

%description
Character encoding aliases for legacy web content.

%prep
%oreon_sha256
%autosetup -n webencodings-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
python3 -c 'import webencodings'

%files -f %{_builddir}/%{name}.files

%changelog
%autochangelog
