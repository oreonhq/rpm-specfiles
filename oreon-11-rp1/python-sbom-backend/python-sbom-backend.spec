# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 2c84213b403651550fe36053b90ef825346d20d69f93f56e835950b824bf13e4
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-sbom-backend
Version:        0.1.2
Release:        1%{?dist}
Summary:        Add a software bill of materials to wheels built with your existing Python build backend
License:        MIT
URL:            https://github.com/tox-dev/python-sbom
Source0:        https://files.pythonhosted.org/packages/d7/6a/9751679fadb651ca4566fef14e5c7edad316ef885e6f5f5a089c4ffc5ba6/python_sbom_backend-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  oreon-rpm-macros
BuildRequires:  python3-devel
BuildRequires:  python3-build
BuildRequires:  python3-installer
BuildRequires:  python3-flit-core

%description
Add a software bill of materials to wheels built with your existing Python build backend.

%package -n python3-sbom-backend
Summary:        %{summary}
Requires:       python3
Provides:       python3dist(python-sbom-backend) = %{version}

%description -n python3-sbom-backend
Add a software bill of materials to wheels built with your existing Python build backend.

%prep
%oreon_sha256
%autosetup -n python_sbom_backend-%{version}

%build
python3 -m build --wheel --no-isolation

%install
python3 -m installer --destdir %{buildroot} dist/*.whl
%oreon_filelist

%check
PYTHONPATH=%{buildroot}%{python3_sitelib} python3 -c 'import python_sbom_backend'

%files -n python3-sbom-backend -f %{_builddir}/%{name}.files
%license LICENSE

%changelog
%autochangelog
