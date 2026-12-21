# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 6c5822b7b756a99a356b915dd1267f52ab8a4efaa135963bd7f4bd5d368f71d7
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-expandvars
Version:        1.1.2
Release:        %{autorelease}
Summary:        Expand system variables Unix style
License:        MIT
URL:            https://github.com/sayanarijit/expandvars
Source0:        %{pypi_source expandvars}
BuildArch:      noarch

%global common_description %{expand:
Expand system variables Unix style.
}

%description %{common_description}

%package -n python3-expandvars
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-expandvars %{common_description}

%prep
%oreon_sha256
%autosetup -n expandvars-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l expandvars

%check
%pyproject_check_import -t

%files -n python3-expandvars -f %{pyproject_files}
%doc README.md

%changelog
%autochangelog
