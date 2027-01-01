# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 8bd026d6f6b15d6c00d7ae8ff853aec50981496e1fb73a171c0f3ec7c29fda95
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name: python3-sbom
Version: 0.7.1
Release: 1%{?dist}
Summary: Software bill of materials helpers
License: MIT
URL: https://pypi.org/project/python-sbom/
Source0: https://files.pythonhosted.org/packages/a8/31/70b97fdb048047f113280272c655676285e70c62f3af78389af32c515c07/python_sbom-0.7.1.tar.gz
BuildArch: noarch

BuildRequires: oreon-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-build
BuildRequires: python3-installer
BuildRequires: python3-hatchling
BuildRequires: python3-hatch-vcs
BuildRequires: python3-hatch-fancy-pypi-readme
BuildRequires: python3-setuptools
BuildRequires: python3-packageurl
BuildRequires: python3-packaging
BuildRequires: python3-zipremove
Requires: python3
Requires: python3-installer
Requires: python3-packageurl
Requires: python3-packaging
Requires: python3-zipremove

%description
Software bill of materials helpers

%package -n python3-sbom+hatch
Summary: Metapackage for python3-sbom, hatch extras
Requires: python3-sbom = %{version}-%{release}
Requires: python3-hatchling
Provides: python3dist(python-sbom[hatch]) = %{version}

%description -n python3-sbom+hatch
This is a metapackage bringing in the hatch extras requirements for python3-sbom.

%prep
%oreon_sha256
%autosetup -n python_sbom-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
cd %{_builddir}
PYTHONPATH=%{buildroot}%{python3_sitelib} python3 -c 'import python_sbom'

%files -f %{_builddir}/%{name}.files

%files -n python3-sbom+hatch

%changelog
%autochangelog
