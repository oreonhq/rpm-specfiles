# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 08695f5cb7ed6e0531a20572697297273c47b8cae5a63ffc6d6ed5c201be6e44
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-colorama
Version:        0.4.6
Release:        %{autorelease}
Summary:        Cross-platform colored terminal text
License:        MIT
URL:            https://github.com/tartley/colorama
Source0:        %{pypi_source colorama}
BuildArch:      noarch

%global common_description %{expand:
Cross-platform colored terminal text.
}

%description %{common_description}

%package -n python3-colorama
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel

%description -n python3-colorama %{common_description}

%prep
%oreon_sha256
%autosetup -n colorama-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l colorama

%check
%pyproject_check_import -t

%files -n python3-colorama -f %{pyproject_files}
%doc CHANGELOG.rst README.rst

%changelog
%autochangelog
