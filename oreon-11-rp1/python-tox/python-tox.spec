# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash edb1f1c35f37ad6a8e67d3ce0cf9c06d176da33bf1b6e1f1751e502b8e2a6d20
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-tox
Version:        4.71.1
Release:        %{autorelease}
Summary:        tox is a generic virtualenv management and test command line tool
License:        MIT
URL:            https://tox.wiki
Source0:        %{pypi_source tox}
BuildArch:      noarch

%global common_description %{expand:
tox is a generic virtualenv management and test command line tool.
}

%description %{common_description}

%package -n python3-tox
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-tox %{common_description}

%prep
%oreon_sha256
%autosetup -n tox-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l tox

%check
%pyproject_check_import -t

%files -n python3-tox -f %{pyproject_files}
%{_bindir}/tox
%{_mandir}/man1/tox.1*

%changelog
%autochangelog
