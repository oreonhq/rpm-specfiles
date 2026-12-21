# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash ff6b113f50bc066a698db5d944d2c6dc7507168dd3341e255a8892fd0715a558
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-propcache
Version:        0.5.4
Release:        %{autorelease}
Summary:        Accelerated property cache
License:        MIT
URL:            https://github.com/aio-libs/propcache
Source0:        %{pypi_source propcache}

%global common_description %{expand:
Accelerated property cache.
}

%description %{common_description}

%package -n python3-propcache
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel
BuildRequires:  clang
BuildRequires:  gcc

%description -n python3-propcache %{common_description}

%prep
%oreon_sha256
%autosetup -n propcache-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l propcache

%check
%pyproject_check_import -t

%files -n python3-propcache -f %{pyproject_files}
%doc CHANGES CHANGES.rst README.rst

%changelog
%autochangelog
