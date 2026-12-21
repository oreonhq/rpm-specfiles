# Copyright (C) 2026 Oreon HQ
# SPDX-License-Identifier: GPL-2.0-or-later

%global source0_hash 03dd38de09bc213e9a8b29761eec33ee1d5318dac0e49d8af36e4d27830e23a7
%{!?oreon_bootstrap:%global oreon_bootstrap %{nil}}
%bcond bootstrap 0
%oreon_bootstrap

Name:           python-yarl
Version:        1.25.1
Release:        %{autorelease}
Summary:        Yet another URL library
License:        MIT
URL:            https://github.com/aio-libs/yarl
Source0:        %{pypi_source yarl}
Patch0:         yarl-no-release-flags.patch

%global common_description %{expand:
Yet another URL library.
}

%description %{common_description}

%package -n python3-yarl
Summary:        %{summary}
BuildRequires: oreon-rpm-macros
BuildRequires:  pyproject-rpm-macros >= 1.24.0-13
BuildRequires:  python3-devel
BuildRequires:  clang
BuildRequires:  gcc

%description -n python3-yarl %{common_description}

%prep
%oreon_sha256
%autosetup -n yarl-%{version} -p1

%generate_buildrequires
export YARL_NO_BUILD_OPTIMIZATION_FLAGS=1
export CFLAGS="%{build_cflags} -gdwarf-4 -DNDEBUG"
%pyproject_buildrequires

%build
export YARL_NO_BUILD_OPTIMIZATION_FLAGS=1
export CFLAGS="%{build_cflags} -gdwarf-4 -DNDEBUG"
export CXXFLAGS="%{build_cxxflags} -gdwarf-4 -DNDEBUG"
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l yarl

%check
%pyproject_check_import -t

%files -n python3-yarl -f %{pyproject_files}
%doc CHANGES CHANGES.rst README.rst

%changelog
%autochangelog
