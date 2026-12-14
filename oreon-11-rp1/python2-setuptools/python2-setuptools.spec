# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4334fc63121aafb1cc98fd5ae5dd47ea8ad4a38ad638b47af03a686deb14ef5b
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

%global module setuptools

Summary:        Python 2.0 Distutils Enhancements
Name:           python2-%{module}
Version:        46.4.0
Release:        1%{?dist}
License:        MIT
URL:            https://pypi.org/project/setuptools/
Source0:        https://files.pythonhosted.org/packages/source/s/setuptools/setuptools-%{version}.zip
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  python2
Requires:       python2-pkg-resources = %{version}-%{release}

%description
A collection of enhancements to the Python 2.x distutils that allow
you to more easily build and distribute Python packages, especially
ones that have dependencies on other packages.

%package -n python2-pkg-resources
Summary:        Runtime module to access python 2 resources

%description -n python2-pkg-resources
Module used to find and manage Python 2.x package/version dependencies and access
bundled files and resources, including those inside of zipped .egg files.

%prep
%oreon_sha256
%autosetup -n %{module}-%{version}

%build
export CFLAGS="%{optflags}"

python2 setup.py build

%install
python2 setup.py install --root=%{buildroot}
find %{buildroot}%{python2_sitelib} -name '*.exe' -delete
rm -f %{buildroot}%{_bindir}/easy_install

%files
%license LICENSE
%{_bindir}/easy_install-%{py2_ver}
%{py2_puresitedir}/*
%exclude %{py2_puresitedir}/pkg_resources

%files -n python2-pkg-resources
%{py2_puresitedir}/pkg_resources

%changelog
%autochangelog
