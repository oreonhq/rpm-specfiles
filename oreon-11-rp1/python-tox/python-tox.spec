# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4ba07e0fba341e3b16740fd227282bbb7098b856eafab6ee2d20140cff4d77c0
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-tox
Version:        4.67.21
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
