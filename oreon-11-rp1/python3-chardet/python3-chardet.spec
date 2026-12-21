# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 1b3b6ff479a8c414bc3fa2c0852995695c4a026dcd6d0633b2dd092ca39c1cf7
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: python3-chardet
Version: 5.2.0
Release: 1%{?dist}
Summary: Universal character encoding detector
License: LGPL-2.1-or-later
URL: https://pypi.org/project/chardet/
Source0: https://files.pythonhosted.org/packages/f3/0d/f7b6ab21ec75897ed80c17d79b15951a719226b9fababf1e40ea74d69079/chardet-5.2.0.tar.gz
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-setuptools
BuildRequires: python3-wheel
Requires: python3
Provides: python3dist(chardet) = %{version}
Provides: python3.15dist(chardet) = %{version}

%description
Universal character encoding detector.

%prep
%oreon_sha256
%autosetup -n chardet-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
python3 -c 'import chardet'

%files -f %{_builddir}/%{name}.files

%changelog
%autochangelog
