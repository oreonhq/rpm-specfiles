# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 4a5a6631ce937fafac457104a40d558785a658bbdca5c49b6295bc3fd651907f
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-pkgconfig
Version:        1.6.0
Release:        %{autorelease}
Summary:        Interface Python with pkg-config
License:        MIT
URL:            https://github.com/matze/pkgconfig
Source0:        %{pypi_source pkgconfig}
BuildArch:      noarch

%global common_description %{expand:
Interface Python with pkg-config.
}

%description %{common_description}

%package -n python3-pkgconfig
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel
Requires:       pkgconf

%description -n python3-pkgconfig %{common_description}

%prep
%oreon_sha256
%autosetup -n pkgconfig-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l pkgconfig

%check
%pyproject_check_import -t

%files -n python3-pkgconfig -f %{pyproject_files}
%doc README.rst

%changelog
%autochangelog
