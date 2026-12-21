# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash e8af3e6f1bdbc31fd762b094133b478b89988eaebc63cbe82b1d9e3bbd15cede
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-multidict
Version:        7.2.1
Release:        %{autorelease}
Summary:        multidict implementation
License:        Apache-2.0
URL:            https://github.com/aio-libs/multidict
Source0:        %{pypi_source multidict}

%global common_description %{expand:
multidict implementation.
}

%description %{common_description}

%package -n python3-multidict
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  python3-devel
BuildRequires:  clang
BuildRequires:  gcc

%description -n python3-multidict %{common_description}

%prep
%oreon_sha256
%autosetup -n multidict-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l multidict

%check
%pyproject_check_import -t

%files -n python3-multidict -f %{pyproject_files}
%doc CHANGES CHANGES.rst README.rst

%changelog
%autochangelog
