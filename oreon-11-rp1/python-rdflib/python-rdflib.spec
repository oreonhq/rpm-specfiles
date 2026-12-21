# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6c831288d5e4a5a7ece85d0ccde9877d512a3d0f02d7c06455d00d6d0ea379df

%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-rdflib
Version:        7.6.0
Release:        1%{?dist}
Summary:        Python library for working with RDF
License:        BSD-3-Clause
URL:            https://github.com/RDFLib/rdflib
Source0:        https://files.pythonhosted.org/packages/source/r/rdflib/rdflib-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3-pyparsing

%description
RDFLib is a Python library for working with RDF, a simple yet powerful
language for representing information as graphs.

%package -n python3-rdflib
Summary:        Python library for working with RDF
Requires:       python3-pyparsing
Provides:       python3dist(rdflib) = %{version}

%description -n python3-rdflib
RDFLib is a Python library for working with RDF, a simple yet powerful
language for representing information as graphs.

%prep
%oreon_sha256
%autosetup -n rdflib-%{version} -p1

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%oreon_autosplit \
  python3-rdflib:%{_bindir} \
  python3-rdflib:%{python3_sitelib}

%check
export PYTHONPATH=%{buildroot}%{python3_sitelib}
python3 -c 'import rdflib; print(rdflib.__version__)'

%oreon_files -n python3-rdflib
%license LICENSE
%doc README.md

%changelog
%autochangelog
